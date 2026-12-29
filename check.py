#!/usr/bin/env python3
"""Reads every example of the specification with clang, and says where the text and clang differ.

    python3 check.py

An example is a block that begins with ```objc. What may stand after that:
    body            it belongs inside of a function
    reject="text"   clang refuses it, and the error has this text
    warn="text"     clang takes it, with a warning that has this text
    mrc             without automatic reference counting
A block without `reject` or `warn` is taken without a word."""
import concurrent.futures as cf
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CLANG = os.environ.get("CLANG", "clang")
FLAGS = ["-x", "objective-c", "-std=gnu17", "-target", "arm64-apple-macosx14.0", "-nostdinc", "-fsyntax-only", "-fblocks", "-Wall",
         "-Wno-unused", "-Wno-objc-root-class", "-fno-color-diagnostics", "-fno-caret-diagnostics", "-include", str(HERE / "support/prelude.h"),
         "-fmodules", "-fno-implicit-module-maps", f"-fmodule-map-file={HERE / 'support/module.modulemap'}"]
BLOCK = re.compile(r"^```objc([^\n]*)\n(.*?)^```$", re.M | re.S)


def examples(path):
    text = path.read_text()
    for m in BLOCK.finditer(text):
        info = dict((k, v) for k, v in re.findall(r'(\w+)(?:="([^"]*)")?', m[1]))
        unknown = set(info) - {"body", "reject", "warn", "mrc"}
        yield path, text[:m.start()].count("\n") + 1, info, m[2], unknown


def read(example):
    path, line, info, code, unknown = example
    where = f"{path.relative_to(HERE)}:{line}"
    if unknown:
        return f"{where}: what is {', '.join(unknown)}?"
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "a.m"
        f.write_text(f"void example(void) {{\n{code}}}\n" if "body" in info else code)
        arc = [] if "mrc" in info else ["-fobjc-arc", "-fobjc-weak"]
        r = subprocess.run([CLANG, *FLAGS, f"-fmodules-cache-path={d}/cache", *arc, f], capture_output=True, text=True)
    out = r.stdout + r.stderr
    want = info.get("reject")
    if want is not None:
        ok = r.returncode != 0 and want in out
    elif "warn" in info:
        ok = r.returncode == 0 and info["warn"] in out
    else:
        ok = r.returncode == 0 and "warning:" not in out
    return None if ok else f"{where}: {'should be refused with: ' + want if want is not None else 'should be taken' + (' with a warning: ' + info['warn'] if 'warn' in info else '')}\n{out.strip()}\n"


def uncovered():
    """The words of support/words.txt, taken from clang's source, that no chapter speaks of."""
    text = "\n".join(p.read_text() for p in sorted((HERE / "spec").glob("*.md")))
    words = [w for l in (HERE / "support/words.txt").read_text().split("\n") if l and not l.startswith("#") for w in l.split()]
    return [w for w in words if not re.search(rf"(?<![\w@]){re.escape(w)}(?!\w)", text)]


def main():
    files = sorted((HERE / "spec").glob("*.md"))
    if not shutil.which(CLANG):
        sys.exit(f"there is no `{CLANG}`")
    all_ = [e for f in files for e in examples(f)]
    with cf.ThreadPoolExecutor(4) as pool:
        wrong = [w for w in pool.map(read, all_) if w]
    missing = uncovered()
    for w in wrong:
        print(w)
    if missing:
        print("no chapter speaks of:", ", ".join(missing))
    print(f"{len(all_) - len(wrong)} of {len(all_)} examples are as the text says")
    return bool(wrong or missing)


if __name__ == "__main__":
    sys.exit(main())
