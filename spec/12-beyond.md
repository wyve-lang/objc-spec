# 12. Attributes, modules and versions

## Attributes of classes and methods

| Attribute | On | What it says |
|---|---|---|
| `objc_designated_initializer` | a method | the `init` that the others have to end in |
| `objc_requires_super` | a method | one that overrides it has to call it |
| `objc_direct` | a method | it is called as a C function is, and cannot be overridden |
| `objc_direct_members` | an implementation, a category or an extension | all in it are `objc_direct` |
| `objc_subclassing_restricted` | a class | nothing can be built on it |
| `objc_runtime_name("…")` | a class or a protocol | its name in the running program |
| `objc_runtime_visible`, `objc_class_stub`, `objc_nonlazy_class` | a class | how the runtime finds and loads it |
| `objc_exception` | a class | it is thrown, also across libraries |
| `objc_independent_class` | a type | it is no object, though it looks like one |
| `objc_boxable` | a struct | `@(…)` takes it |
| `ns_error_domain(…)` | an enumeration | the errors that its numbers belong to |

```objc
@interface Ball : NSObject
- (instancetype)initWithSpeed:(double)speed __attribute__((objc_designated_initializer));
- (void)reset __attribute__((objc_requires_super));
- (double)energy __attribute__((objc_direct));
@end
```

```objc warn="method possibly missing a [super reset] call"
@interface Ball : NSObject
- (void)reset __attribute__((objc_requires_super));
@end
@interface Fast : Ball
@end
@implementation Fast
- (void)reset { }
@end
```

```objc reject="cannot subclass a class that was declared with the 'objc_subclassing_restricted' attribute"
__attribute__((objc_subclassing_restricted))
@interface Last : NSObject
@end
@interface More : Last
@end
```

```objc reject="methods that override superclass methods cannot be direct"
@interface Ball : NSObject
- (void)move;
@end
@interface Fast : Ball
- (void)move __attribute__((objc_direct));
@end
```

## Enumerations of a fixed type

`NS_ENUM` and `NS_OPTIONS` are macros around this form, which C has since C23, too.

```objc
typedef enum : NSUInteger { ColorRed, ColorGreen = 5 } Color;
typedef enum Side : unsigned char { SideLeft, SideRight } Side;
Color color = ColorGreen;
```

A `switch` that forgets a value is a warning.

```objc warn="enumeration value 'ColorGreen' not handled in switch"
typedef enum : int { ColorRed, ColorGreen } Color;
int example(Color c) { switch (c) { case ColorRed: return 1; } return 0; }
```

## Modules

```ebnf
module-import = "@import" identifier { "." identifier } ";" ;
```

```objc
@import Shapes;
@import Shapes.Round;
int four = 4;
int example(void) { return cornersOf(four) + (int)radiusOf(four); }
```

`#import "file.h"` is `#include` that takes a file once.

## Which system it runs on

```objc
@interface Screen : NSObject
- (void)glow __attribute__((availability(macos, introduced=15.0)));
@end
void example(Screen *screen) {
    if (@available(macOS 15.0, *)) { [screen glow]; }
}
```

```objc warn="'glow' is only available on macOS 15.0 or newer"
@interface Screen : NSObject
- (void)glow __attribute__((availability(macos, introduced=15.0)));
@end
void example(Screen *screen) { [screen glow]; }
```

## Asking the compiler

`__has_feature(x)` is 1 if clang has `x`. For Objective-C there are:

| | |
|---|---|
| Memory | `objc_arc`, `objc_arr`, `objc_arc_weak`, `objc_arc_fields`, `objc_bridge_id`, `objc_bridge_id_on_typedefs` |
| Literals | `objc_array_literals`, `objc_dictionary_literals`, `objc_boxed_expressions`, `objc_boxed_nsvalue_expressions`, `objc_subscripting`, `objc_bool` |
| Types | `objc_instancetype`, `objc_kindof`, `objc_generics`, `objc_generics_variance`, `objc_fixed_enum` |
| Properties | `objc_default_synthesize_properties`, `objc_property_explicit_atomic`, `objc_class_property` |
| The rest | `objc_modules`, `objc_nonfragile_abi`, `objc_weak_class`, `objc_protocol_qualifier_mangling`, `objc_c_static_assert`, `objc_cxx_static_assert` |

```objc
#if !__has_feature(objc_arc) || !__has_feature(objc_generics)
#error this file is written for ARC
#endif
```
