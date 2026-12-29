# 11. Memory

With *automatic reference counting* (ARC) clang counts who holds an object, and lets it go when nobody does. Its own
[specification](https://clang.llvm.org/docs/AutomaticReferenceCounting.html) is the exact one. This chapter is about what one writes.

## Who holds it

| | |
|---|---|
| `__strong` | holds it. What a variable is without a word |
| `__weak` | does not hold it, and is `nil` once it is gone |
| `__unsafe_unretained` | does not hold it, and nobody says when it is gone |
| `__autoreleasing` | for `NSError **` and the like: the pool holds it |

```objc
BOOL save(NSError *__autoreleasing *error);
void example(NSObject *object) {
    __weak NSObject *weakly = object;
    __unsafe_unretained NSObject *loosely = object;
    NSError *error;
    if (!save(&error)) { NSLog(@"%@", error); }
}
```

With ARC one cannot do the counting by hand.

```objc reject="ARC forbids explicit message send of 'retain'"
@interface Old : NSObject
- (id)retain;
@end
void example(Old *old) { [old retain]; }
```

```objc mrc
@interface Old : NSObject
- (id)retain;
- (oneway void)release;
@end
void example(Old *old) { [old retain]; [old release]; }
```

A `dealloc` does not call that of `super`; ARC does.

## Between objects and C pointers

| | |
|---|---|
| `(__bridge T)x` | changes the type only |
| `(__bridge_retained T)x` | C holds it from now on. Also written `__bridge_retain` |
| `(__bridge_transfer T)x` | C held it, and ARC does from now on |

```objc
void example(NSObject *object) {
    void *raw = (__bridge void *)object;
    void *held = (__bridge_retained void *)object;
    NSObject *back = (__bridge_transfer NSObject *)held;
}
```

```objc reject="requires a bridged cast"
void example(NSObject *object) { void *raw = (void *)object; }
```

`objc_bridge`, `objc_bridge_mutable` and `objc_bridge_related` tell which class a C type belongs to.

## Which methods give an object away

A method whose name begins with `alloc`, `new`, `copy`, `mutableCopy` or `init` gives its caller an object to hold. These
attributes say otherwise, or say it for other names: `ns_returns_retained`, `ns_returns_not_retained`, `ns_returns_autoreleased`,
`ns_consumed` for an argument, `ns_consumes_self` for the receiver, and `objc_method_family(none)` for a name that only looks so.

```objc
@interface Shop : NSObject
- (NSObject *)newest __attribute__((objc_method_family(none)));
- (NSObject *)newsOfToday __attribute__((ns_returns_not_retained));
- (NSObject *)takeOne __attribute__((ns_returns_retained));
@end
```

More of them: `objc_precise_lifetime` keeps a local object to the end of its block, `objc_externally_retained` says that somebody
else holds a parameter, `objc_returns_inner_pointer` that a result lives only as long as the receiver, and
`objc_arc_weak_reference_unavailable` that a class cannot be held weakly. `objc_ownership` is what `__strong` and its like are
made of, and `objc_gc` belongs to the garbage collector, which is gone.
