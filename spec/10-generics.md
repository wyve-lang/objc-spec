# 10. Classes with type parameters

```ebnf
type-parameters = "<" type-parameter { "," type-parameter } ">" ;
type-parameter  = [ "__covariant" | "__contravariant" ] identifier [ ":" type-name ] ;
type-arguments  = "<" type-name { "," type-name } ">" ;
```

```objc
@interface Stack<T : id <NSCopying>> : NSObject
- (void)push:(T)object;
- (T)pop;
@end

NSUInteger example(Stack<NSString *> *names) {
    [names push:@"hello"];
    return [names pop].length;
}
```

The arguments are types of objects. In the running program they are gone: a `Stack<NSString *>` is a `Stack`.

```objc body reject="type argument 'int' is neither an Objective-C object nor a block type"
NSArray<int> *numbers;
```

An object of another type is a warning.

```objc warn="incompatible pointer types"
void example(NSMutableArray<NSString *> *names) { [names addObject:@3]; }
```

With `__covariant`, a class of a subtype can stand where one of the type is wanted, as `NSArray<NSMutableArray *> *` for
`NSArray<NSArray *> *`. With `__contravariant` it is the other way round. Without either, the arguments have to be the same.

```objc
void example(NSArray<NSMutableArray *> *some) { NSArray<NSArray *> *all = some; }
```

```objc warn="incompatible pointer types"
void example(NSMutableArray<NSMutableArray *> *some) { NSMutableArray<NSArray *> *all = some; }
```

The type parameters can be used in the interface and in categories, but not in the `@implementation`.

```objc reject="use of undeclared identifier 'T'"
@interface Stack<T> : NSObject
- (void)push:(id)object;
@end
@implementation Stack
- (void)push:(id)object { T one = object; }
@end
```

## `__kindof`

`__kindof View *` is a `View` or something built on it. It goes to a subclass without a cast.

```objc
@interface View : NSObject
- (__kindof View *)viewNamed:(NSString *)name;
@end
@interface Button : View
@end

void example(View *view) { Button *ok = [view viewNamed:@"ok"]; }
```
