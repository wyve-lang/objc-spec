# 3. Protocols

A protocol is a list of methods and properties that a class can promise to have.

```ebnf
protocol-definition = "@protocol" identifier [ protocol-list ] { interface-item } "@end" ;
protocol-forward    = "@protocol" identifier { "," identifier } ";" ;
protocol-expression = "@protocol" "(" identifier ")" ;
```

What stands after `@optional` need not be there, and what stands after `@required` must. Without either, it must.

```objc
@protocol Moving <NSObject>
@property (readonly) double speed;
- (void)moveBy:(double)time;
@optional
- (void)stop;
@end

@interface Ball : NSObject <Moving>
@end
@implementation Ball
@synthesize speed = _speed;
- (void)moveBy:(double)time { }
@end
```

A class that does not keep its promise is a warning.

```objc warn="method 'moveBy:' in protocol 'Moving' not implemented"
@protocol Moving
- (void)moveBy:(double)time;
@end
@interface Ball : NSObject <Moving>
@end
@implementation Ball
@end
```

## Protocols in types

`id <P>` is any object that has promised `P`, and `Ball <P> *` a `Ball` that has. There can be several.

```objc
@protocol Moving
- (void)moveBy:(double)time;
@end

void step(id <Moving> thing, NSObject <Moving, NSCopying> *other) {
    [thing moveBy:1];
    [other moveBy:1];
}
```

```objc warn="incompatible type"
@protocol Moving
@end
void step(id <Moving> thing);
void example(NSString *text) { step(text); }
```

## Asking the running program

`@protocol(P)` is an object of class `Protocol`.

```objc body
BOOL can = [@"hello" conformsToProtocol:@protocol(NSCopying)];
```

A protocol with the attribute `objc_non_runtime_protocol` exists only while compiling. One with
`objc_protocol_requires_explicit_implementation` does not count what a superclass has as keeping the promise.

```objc
__attribute__((objc_non_runtime_protocol))
@protocol Quiet
@end
__attribute__((objc_protocol_requires_explicit_implementation))
@protocol Strict
- (void)check;
@end
```
