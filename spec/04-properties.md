# 4. Declared properties

A property declares a method to read a value, one to set it, and as a rule the variable that holds it.

```ebnf
property           = "@property" [ "(" property-attribute { "," property-attribute } ")" ] struct-declaration ;
property-attribute = "readonly" | "readwrite" | "atomic" | "nonatomic"
                   | "strong" | "retain" | "copy" | "weak" | "assign" | "unsafe_unretained"
                   | "getter" "=" identifier | "setter" "=" identifier ":"
                   | "nonnull" | "nullable" | "null_unspecified" | "null_resettable"
                   | "class" | "direct" ;
```

```objc
@interface Ball : NSObject
@property (nonatomic) double x, y;
@property (nonatomic, copy) NSString *name;
@property (nonatomic, readonly) double speed;
@property (nonatomic, getter=isMoving) BOOL moving;
@property (class, readonly) Ball *standard;
@end

void example(Ball *ball) {
    ball.x += 1;
    if (ball.isMoving) { ball.name = Ball.standard.name; }
}
```

## Attributes

| Group | Attributes | Without any |
|---|---|---|
| May it be set? | `readwrite`, `readonly` | `readwrite` |
| Who keeps the object alive? | `strong` (also called `retain`), `copy`, `weak`, `assign`, `unsafe_unretained` | `strong` for objects with ARC, else `assign` |
| Is reading and setting one step for other threads? | `atomic`, `nonatomic` | `atomic` |
| What are the methods called? | `getter=name`, `setter=name:` | `name` and `setName:` |
| May it be `nil`? (chapter 9) | `nonnull`, `nullable`, `null_unspecified`, `null_resettable` | not said |
| Whose is it? | `class`: of the class, and not of its objects | of the objects |
| How is it called? | `direct`: as a C function is (chapter 12) | by a message |

Two of one group exclude each other.

```objc reject="property attributes 'copy' and 'weak' are mutually exclusive"
@interface Ball : NSObject
@property (copy, weak) NSString *name;
@end
```

A property that is `readonly` has no method to set it.

```objc reject="assignment to readonly property"
void example(NSString *text) { text.length = 3; }
```

`strong`, `copy` and `weak` are about objects.

```objc reject="property with 'weak' attribute must be of object type"
@interface Ball : NSObject
@property (weak) int x;
@end
```

`null_resettable` can be set to `nil`, and then gives a value of its own.

```objc
@interface View : NSObject
@property (null_resettable, copy) NSString *title;
@end
@implementation View
- (NSString *)title { return @"none"; }
- (void)setTitle:(NSString *)title { }
@end
```

## Where the value is

```ebnf
property-synthesis = "@synthesize" property-variable { "," property-variable } ";" ;
property-variable  = identifier [ "=" identifier ] ;
property-dynamic   = "@dynamic" [ "(" "class" ")" ] identifier { "," identifier } ";" ;
```

If neither is written, clang makes the variable `_name` and the methods that are not there. `@synthesize name = variable;` chooses
the name of the variable, and `@synthesize name;` calls it `name`. `@dynamic name;` says that the methods will be there when the
program runs.

```objc
@interface Ball : NSObject
@property double x, y, z;
@end
@implementation Ball
@synthesize y, z = depth;
- (double)sum { return _x + y + depth; }
@end
@interface Late : NSObject
@property double x;
@end
@implementation Late
@dynamic x;
@end
```

A property in a category or a protocol gets no variable. One of the class (`class`) does not either.

```objc warn="class property 'count' requires method 'count' to be defined"
@interface Ball : NSObject
@property (class) int count;
@end
@implementation Ball
@end
```

The class attribute `objc_requires_property_definitions` takes the automatic variables away.

```objc warn="property 'x' requires method 'x' to be defined"
__attribute__((objc_requires_property_definitions))
@interface Ball : NSObject
@property int x;
@end
@implementation Ball
@end
```
