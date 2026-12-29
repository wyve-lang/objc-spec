# 9. May it be `nil`?

| For pointers anywhere | For methods and properties | |
|---|---|---|
| `_Nonnull` | `nonnull` | never `nil` |
| `_Nullable` | `nullable` | may be `nil` |
| `_Null_unspecified` | `null_unspecified` | nobody has said |

The words with a line go after the `*`, as `const` does. The others go first between the parentheses.

```objc
@interface Book : NSObject
@property (nonnull, copy) NSString *title;
- (nullable NSString *)noteOnPage:(NSUInteger)page;
@end
NSString *_Nullable find(NSString *_Nonnull key);
```

Between these two lines, each simple pointer that says nothing is `nonnull`.

```objc
#pragma clang assume_nonnull begin
@interface Shelf : NSObject
- (NSString *)labelOf:(NSObject *)book;
- (nullable NSObject *)lastBook;
@end
#pragma clang assume_nonnull end
```

This is a promise to the reader and to clang, and not a type of its own. Only a `nil` that is written there is warned of.

```objc warn="null passed to a callee that requires a non-null argument"
void show(NSString *_Nonnull text);
void example(void) { show(nil); }
```
