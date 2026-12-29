# 6. Statements

Objective-C has all statements of C, and these.

## Fast enumeration

```ebnf
for-in-statement = "for" "(" ( declaration-specifiers declarator | expression ) "in" expression ")" statement ;
```

It goes through every object of a collection. The collection has to be an object that has
`countByEnumeratingWithState:objects:count:`, the one method of `NSFastEnumeration`; of a dictionary one gets the keys.

```objc
void example(NSArray<NSString *> *names, NSDictionary<NSString *, NSNumber *> *ages) {
    for (NSString *name in names) {
        if (name.length == 0) { continue; }
        NSLog(@"%@", ages[name]);
    }
    NSString *last;
    for (last in names) { }
}
```

What it gives is always an object.

```objc reject="selector element type 'int' is not a valid object"
void example(NSArray<NSNumber *> *numbers) { for (int x in numbers) { } }
```

## Exceptions

```ebnf
try-statement   = "@try" compound-statement { catch-clause } [ "@finally" compound-statement ] ;
catch-clause    = "@catch" "(" ( parameter-declaration | "..." ) ")" compound-statement ;
throw-statement = "@throw" [ expression ] ";" ;
```

The first `@catch` whose class fits takes the exception. `@catch (...)` takes everything. `@finally` runs whichever way the
others end. `@throw;` without an object is only for a `@catch`, and throws the same again.

```objc body
@try {
    @throw [NSException new];
} @catch (NSException *e) {
    NSLog(@"%@", e.reason);
} @catch (...) {
    @throw;
} @finally {
    NSLog(@"done");
}
```

```objc body reject="@try statement without a @catch and @finally clause"
@try { }
```

```objc body reject="@throw (rethrow) used outside of a @catch block"
@throw;
```

## One thread at a time

```ebnf
synchronized-statement = "@synchronized" "(" expression ")" compound-statement ;
```

While a thread is in the block, another that comes to a `@synchronized` with the same object waits.

```objc
void example(NSObject *lock) { @synchronized (lock) { NSLog(@"alone"); } }
```

## Pools

```ebnf
autoreleasepool-statement = "@autoreleasepool" compound-statement ;
```

Objects that were *autoreleased* inside of the block are let go at its end.

```objc body
for (int i = 0; i < 10; i++) {
    @autoreleasepool { NSLog(@"%@", [@"hello" uppercaseString]); }
}
```
