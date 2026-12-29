# 7. Literals and subscripts

```ebnf
objc-literal       = string-literal | number-literal | boxed-expression | array-literal | dictionary-literal ;
string-literal     = "@" string { [ "@" ] string } ;
number-literal     = "@" ( character-constant | [ "+" | "-" ] numeric-constant | "YES" | "NO" ) ;
boxed-expression   = "@" "(" expression ")" ;
array-literal      = "@" "[" [ expression { "," expression } [ "," ] ] "]" ;
dictionary-literal = "@" "{" [ pair { "," pair } [ "," ] ] "}" ;
pair               = expression ":" expression ;
```

| Written | Means |
|---|---|
| `@"text"` | a constant `NSString` |
| `@3`, `@3U`, `@3LL`, `@3.5`, `@'a'`, `@YES` | `[NSNumber numberWith…:]` |
| `@(e)` | an object for the value of `e` |
| `@[a, b]` | `[NSArray arrayWithObjects:count:]` |
| `@{k: v}` | `[NSDictionary dictionaryWithObjects:forKeys:count:]` |

```objc body
NSString *text = @"he" @"llo";
NSNumber *three = @3, *minus = @-3, *half = @0.5, *letter = @'a', *yes = @YES;
NSNumber *sum = @(1 + 2);
NSArray<NSNumber *> *some = @[three, @4, @(5),];
NSDictionary<NSString *, NSNumber *> *ages = @{@"ann": @31, @"bob": @7};
```

What stands in an array or a dictionary has to be an object.

```objc body reject="numeric literal must be prefixed by '@' in a collection"
NSArray *numbers = @[1, 2];
```

`@(…)` takes numbers, enumerations, C strings, and structs with the attribute `objc_boxable`.

```objc body reject="illegal type 'void *' used in a boxed expression"
void *p = 0;
id x = @(p);
```

## Subscripts

Between brackets, a number is a place and an object a key.

| Written | Means |
|---|---|
| `a[i]` | `[a objectAtIndexedSubscript:i]` |
| `a[i] = x` | `[a setObject:x atIndexedSubscript:i]` |
| `d[k]` | `[d objectForKeyedSubscript:k]` |
| `d[k] = x` | `[d setObject:x forKeyedSubscript:k]` |

Any class that has these methods can be used so.

```objc
void example(NSMutableArray<NSString *> *names, NSMutableDictionary<NSString *, NSNumber *> *ages) {
    names[0] = names[1];
    ages[names[0]] = @3;
}
```

```objc reject="expected method to write array element not found on object of type 'NSArray<NSString *> *'"
void example(NSArray<NSString *> *names) { names[0] = @"new"; }
```
