# 5. Categories and extensions

## Categories

A category adds methods to a class, also to one whose source one does not have.

```ebnf
category-interface      = "@interface" class-name [ type-parameters ] "(" identifier ")"
                            [ protocol-list ] { interface-item } "@end" ;
category-implementation = "@implementation" class-name "(" identifier ")" { implementation-item } "@end" ;
```

```objc
@interface NSString (Words)
- (NSUInteger)words;
@end
@implementation NSString (Words)
- (NSUInteger)words { return self.length / 5; }
@end

NSUInteger example(void) { return [@"one two" words]; }
```

It cannot add instance variables.

```objc reject="instance variables may not be placed in categories"
@interface NSString (Words) {
    int count;
}
@end
```

If a category has a method that the class has already, which of the two runs is not defined. clang warns where it sees both.

```objc warn="category is implementing a method which will also be implemented by its primary class"
@interface Ball : NSObject
- (void)move;
@end
@implementation Ball
- (void)move { }
@end
@implementation Ball (Again)
- (void)move { }
@end
```

## Class extensions

A category without a name belongs to the class itself. It can add instance variables and properties, and make a property that is
`readonly` for others `readwrite` for the class. It has to come before the `@implementation`.

```ebnf
class-extension = "@interface" class-name [ type-parameters ] "(" ")" [ protocol-list ]
                    [ instance-variables ] { interface-item } "@end" ;
```

```objc
@interface Ball : NSObject
@property (readonly) double speed;
@end

@interface Ball () {
    int hits;
}
@property (readwrite) double speed;
@end

@implementation Ball
- (void)hit { hits++; self.speed = 0; }
@end
```

```objc reject="cannot declare class extension for 'Ball' after class implementation"
@interface Ball : NSObject
@end
@implementation Ball
@end
@interface Ball ()
@property int x;
@end
```
