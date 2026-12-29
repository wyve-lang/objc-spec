# 1. Objects and messages

An object is reached through a pointer to its class, `NSString *`, or by the type `id`, which is a pointer to an object of any
class. `Class` is the type of a class itself, and `SEL` that of a selector. All of them can be `nil`.

```objc body
NSString *text = @"hello";
id anything = text;
Class kind = 0;
```

## Sending a message

```ebnf
message-expression  = "[" receiver message-arguments "]" ;
receiver            = "super" | expression | class-name | type-name ;
message-arguments   = selector-part | { [ selector-part ] ":" argument-list } ;
argument-list       = assignment-expression { "," assignment-expression } ;
```

A message without arguments is one word. With arguments, each stands after a colon, and the words before the colons together
are the *selector*: `objectAtIndexedSubscript:` or `arrayWithObjects:count:`. The words keep their order.

```objc body
NSMutableArray<NSNumber *> *numbers = [NSMutableArray new];
[numbers addObject:@3];
[numbers setObject:@4 atIndexedSubscript:0];
NSUInteger many = [[numbers copy] count];
```

A part of a selector may be empty, so that only its colon is left. After the last part more arguments can follow commas, if the
method takes a variable number.

```objc
@interface Point : NSObject
- (void)move:(int)x :(int)y;
+ (instancetype)pointsWithFormat:(NSString *)format, ...;
@end

void example(Point *p) {
    [p move:1 :2];
    [Point pointsWithFormat:@"%d %d", 1, 2];
}
```

The words of a selector can be keywords of C.

```objc
@interface Loop : NSObject
- (void)for:(int)count do:(void (^)(void))work while:(BOOL)on;
@end

void example(Loop *loop) { [loop for:3 do:^{ } while:YES]; }
```

## What is checked

The class of the receiver decides which methods clang knows. If it knows none by that name, that is an error with automatic
reference counting, and a warning without it.

```objc body reject="no visible @interface for 'NSString' declares the selector 'fly'"
[@"hello" fly];
```

```objc body mrc warn="instance method '-fly' not found"
[@"hello" fly];
```

To an `id` any message can be sent that clang has seen in some class.

```objc body
id anything = @"hello";
[anything uppercaseString];
```

A message to `nil` does nothing and gives zero. This is a rule of the running program, so clang does not speak of it.

## Dot syntax

`object.name` stands for `[object name]`, and `object.name = value` for `[object setName:value]`. It is meant for properties
(chapter 4), and works for any method without arguments that returns something.

```objc body
NSUInteger length = @"hello".length;
NSString *loud = @"hello".uppercaseString;
```

## Selectors

```ebnf
selector-expression = "@selector" "(" selector ")" ;
selector            = selector-part | { [ selector-part ] ":" } ;
```

`@selector(…)` is a constant of type `SEL`. It has the colons, but no arguments.

```objc body
SEL one = @selector(length), two = @selector(arrayWithObjects:count:);
BOOL can = [@"hello" respondsToSelector:one];
```

`@encode(type)` is a C string that describes a type, as the runtime does for the arguments of methods.

```objc body
const char *point = @encode(NSRange);
```
