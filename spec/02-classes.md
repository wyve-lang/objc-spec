# 2. Defining a class

A class has an *interface*, which says what others can do with it, and an *implementation*, which says how.

## The interface

```ebnf
class-interface   = "@interface" class-name [ type-parameters ] [ ":" superclass [ type-arguments ] ]
                      [ protocol-list ] [ instance-variables ] { interface-item } "@end" ;
protocol-list     = "<" identifier { "," identifier } ">" ;
interface-item    = property | method-declaration ";" | "@required" | "@optional" | declaration | ";" ;
```

```objc
@interface Ball : NSObject <NSCopying>
@property (nonatomic) double speed;
- (void)moveBy:(double)time;
+ (instancetype)ballWithSpeed:(double)speed;
@end
```

A class without a superclass is a *root class*, and has to say that it means to be one.

```objc
__attribute__((objc_root_class))
@interface Root
@end
```

`@class` names classes that are declared elsewhere, for when only the name matters.

```ebnf
class-forward = "@class" class-name [ type-parameters ] { "," class-name [ type-parameters ] } ";" ;
```

```objc
@class Ball, Table;
@interface Player : NSObject
- (void)hit:(Ball *)ball on:(Table *)table;
@end
```

## Methods

```ebnf
method-declaration = ( "-" | "+" ) [ method-type ] method-selector [ attributes ] ;
method-type        = "(" { type-qualifier } [ type-name ] ")" ;
method-selector    = selector-part | { keyword-declaration } [ "," "..." ] ;
keyword-declaration = [ selector-part ] ":" [ method-type ] [ attributes ] identifier ;
type-qualifier     = "in" | "out" | "inout" | "oneway" | "bycopy" | "byref"
                   | "nonnull" | "nullable" | "null_unspecified" ;
```

`-` is a method of an object, and `+` one of the class. A type that is left out is `id`.

```objc
@interface Old : NSObject
- first;
- take:other;
@end

void example(Old *old) { id x = [old take:[old first]]; }
```

The colon goes with the word before it, so `move:` and `move` are two methods, and types are no part of the name: a class cannot
have two methods that differ only in them.

```objc reject="duplicate declaration of method 'take:'"
@interface Twice : NSObject
- (void)take:(int)x;
- (void)take:(double)x;
@end
@implementation Twice
- (void)take:(int)x { }
- (void)take:(double)x { }
@end
```

`instancetype` is the class that the message went to, so that a subclass gets its own type back.

```objc
@interface Shape : NSObject
+ (instancetype)shape;
@end
@interface Circle : Shape
@property double radius;
@end

double example(void) { return [Circle shape].radius; }
```

## Instance variables

```ebnf
instance-variables = "{" { visibility | struct-declaration ";" | ";" } "}" ;
visibility         = "@private" | "@protected" | "@public" | "@package" ;
```

They can stand in the interface, the implementation, or a class extension (chapter 5). Without a word they are `@protected` in an
interface: only the class and its subclasses reach them. `@private` is the class alone, `@public` everybody, and `@package` the
library that the class is in.

```objc
@interface Account : NSObject {
    int number;
@public
    double balance;
@private
    int secret;
}
@end

double example(Account *a) { return a->balance; }
```

```objc reject="instance variable 'secret' is private"
@interface Account : NSObject {
@private
    int secret;
}
@end

int example(Account *a) { return a->secret; }
```

## The implementation

```ebnf
class-implementation = "@implementation" class-name [ ":" superclass ] [ instance-variables ]
                         { implementation-item } "@end" ;
implementation-item  = method-definition | "@synthesize" … ";" | "@dynamic" … ";" | declaration | function ;
method-definition    = method-declaration [ ";" ] compound-statement ;
```

Inside of a method `self` is the object, or in a `+` method the class, and `_cmd` the selector. `super` sends a message to the
superclass's method.

```objc
@interface Ball : NSObject {
    double x;
}
- (void)moveBy:(double)d;
@end

@implementation Ball {
    double speed;
}
- (instancetype)init {
    self = [super init];
    if (self) { speed = 1; }
    return self;
}
- (void)moveBy:(double)d { x += speed * d; }
@end
```

A method of the interface that has no definition is a warning, and not an error.

```objc warn="method definition for 'moveBy:' not found"
@interface Ball : NSObject
- (void)moveBy:(double)d;
@end
@implementation Ball
@end
```

`@compatibility_alias` gives a class a second name.

```objc
@compatibility_alias Text NSString;
Text *title = @"hello";
```

`@defs(Class)`, which listed the instance variables of a class inside of a struct, exists only for the old runtime.

```objc reject="use of @defs is not supported"
struct Copy { @defs(NSObject) };
```
