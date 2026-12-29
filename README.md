# Objective-C, as clang reads it

Objective-C has no standard. Apple's *The Objective-C Programming Language* is retired, and what the language is today is what clang
takes. This describes that: the syntax, and the rules that a compiler checks, one chapter for each part.

1. [Objects and messages](spec/01-messages.md)
2. [Defining a class](spec/02-classes.md)
3. [Protocols](spec/03-protocols.md)
4. [Declared properties](spec/04-properties.md)
5. [Categories and extensions](spec/05-categories.md)
6. [Statements](spec/06-statements.md)
7. [Literals and subscripts](spec/07-literals.md)
8. [Blocks](spec/08-blocks.md)
9. [May it be `nil`?](spec/09-nullability.md)
10. [Classes with type parameters](spec/10-generics.md)
11. [Memory](spec/11-memory.md)
12. [Attributes, modules and versions](spec/12-beyond.md)

This is not a document of Apple or LLVM.

## How far it can be trusted

```sh
python3 check.py
```

reads every example with clang. One that the text calls right has to be taken without a warning. One that it calls wrong has to be
refused, with the words that the text gives. It also looks whether the chapters speak of each word in
[`support/words.txt`](support/words.txt): clang's keywords that begin with `@`, its attributes for Objective-C, those of a property,
and the features that `__has_feature` knows.

What only shows when a program runs, such as what a message to `nil` does, is described and not checked. Objective-C++ is not
covered.

## How it was made

The grammar follows the rules that clang's parser states in its own comments (`Parser.h` of clang 21.1.0), put into one notation:
`"…"` is written as it stands, `[ … ]` may be left out, `{ … }` may be there any number of times, and `|` is a choice. The word
lists come from the same version. The examples were checked with Apple clang 21.0.0. The text is our own.

## License

Apache 2.0. clang's comments and word lists are from the [LLVM Project](https://llvm.org), under Apache 2.0 with LLVM exceptions.
