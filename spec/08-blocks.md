# 8. Blocks

A block is a function written where it is used. It can use the variables around it.

```ebnf
block-literal = "^" [ block-result ] [ "(" [ parameter-list ] ")" ] compound-statement ;
block-type    = type "(" "^" [ identifier ] ")" "(" [ parameter-list ] ")" ;
```

```objc body
int (^add)(int, int) = ^(int a, int b) { return a + b; };
void (^hello)(void) = ^{ NSLog(@"hello"); };
int seven = add(3, 4);
hello();
double half = ^double(int x) { return x / 2.0; }(7);
```

The type that it returns is that of its `return` statements, which have to agree, unless it is written after the `^`.

```objc body reject="return type 'double' must match previous return type 'int'"
id f = ^(int x) { if (x) { return 1; } return 0.5; };
```

As a parameter of a method the type is written `(int (^)(int))name`, and a `typedef` makes it easier to read.

```objc
typedef BOOL (^Test)(NSString *text);
@interface Finder : NSObject
- (NSString *)first:(Test)test;
- (void)each:(void (^)(NSString *text, BOOL *stop))work;
@end

void example(Finder *f) {
    [f first:^(NSString *text) { return (BOOL)(text.length > 3); }];
    [f each:^(NSString *text, BOOL *stop) { *stop = YES; }];
}
```

## Variables from outside

A block has a copy of a variable around it, as it was when the block was made, and cannot change it. One that is declared
`__block` is shared.

```objc body
int start = 3;
__block int count = 0;
void (^more)(void) = ^{ count += start; };
more();
```

```objc body reject="variable is not assignable (missing __block type specifier)"
int count = 0;
void (^more)(void) = ^{ count++; };
```

A block is an object, and lives on the stack until it is copied. With ARC this happens by itself where it is stored or returned.
Without ARC one writes `copy`.

```objc
typedef int (^Counter)(void);
Counter counterFrom(int start) {
    __block int at = start;
    return ^{ return at++; };
}
```

A block that uses `self` keeps it alive. If `self` has the block too, neither is ever let go; `__weak` breaks the circle.

```objc
@interface Timer : NSObject
@property (copy) void (^work)(void);
@end
@implementation Timer
- (void)start {
    __weak Timer *weakly = self;
    self.work = ^{ [weakly start]; };
}
@end
```
