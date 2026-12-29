// What the examples need of a class library: declarations only, so that they can be read without Apple's SDK.
#pragma clang system_header
typedef _Bool BOOL;
#define YES __objc_yes
#define NO __objc_no
#define nil ((id)0)
#define NULL ((void *)0)
typedef unsigned long NSUInteger;
typedef long NSInteger;
typedef struct { NSUInteger location, length; } NSRange;
typedef struct { unsigned long state; id __unsafe_unretained *itemsPtr; unsigned long *mutationsPtr; unsigned long extra[5]; } NSFastEnumerationState;
@class NSString, NSNumber, NSArray<T>, NSDictionary<K, V>;
@protocol NSObject
- (BOOL)isEqual:(id)other;
- (BOOL)respondsToSelector:(SEL)selector;
- (BOOL)conformsToProtocol:(Protocol *)protocol;
@end
@protocol NSCopying
- (id)copy;
@end
@protocol NSFastEnumeration
- (NSUInteger)countByEnumeratingWithState:(NSFastEnumerationState *)state objects:(id __unsafe_unretained[])buffer count:(NSUInteger)count;
@end
__attribute__((objc_root_class)) @interface NSObject <NSObject>
+ (instancetype)alloc;
+ (instancetype)new;
- (instancetype)init;
- (void)dealloc;
- (id)copy;
@end
@interface NSString : NSObject <NSCopying>
@property (readonly) NSUInteger length;
- (NSString *)uppercaseString;
@end
@interface NSConstantString : NSString
@end
@interface NSNumber : NSObject <NSCopying>
+ (NSNumber *)numberWithChar:(char)value;
+ (NSNumber *)numberWithInt:(int)value;
+ (NSNumber *)numberWithUnsignedInt:(unsigned)value;
+ (NSNumber *)numberWithLongLong:(long long)value;
+ (NSNumber *)numberWithUnsignedLong:(unsigned long)value;
+ (NSNumber *)numberWithFloat:(float)value;
+ (NSNumber *)numberWithDouble:(double)value;
+ (NSNumber *)numberWithBool:(BOOL)value;
@end
@interface NSArray<__covariant T> : NSObject <NSFastEnumeration, NSCopying>
+ (instancetype)arrayWithObjects:(const T _Nonnull[])objects count:(NSUInteger)count;
@property (readonly) NSUInteger count;
- (T)objectAtIndexedSubscript:(NSUInteger)index;
- (void)enumerateObjectsUsingBlock:(void (^)(T object, NSUInteger index, BOOL *stop))block;
@end
@interface NSMutableArray<T> : NSArray<T>
- (void)addObject:(T)object;
- (void)setObject:(T)object atIndexedSubscript:(NSUInteger)index;
@end
@interface NSDictionary<__covariant K, __covariant V> : NSObject <NSFastEnumeration, NSCopying>
+ (instancetype)dictionaryWithObjects:(const V _Nonnull[])objects forKeys:(const K <NSCopying> _Nonnull[])keys count:(NSUInteger)count;
- (V)objectForKeyedSubscript:(K)key;
@end
@interface NSMutableDictionary<K, V> : NSDictionary<K, V>
- (void)setObject:(V)object forKeyedSubscript:(K <NSCopying>)key;
@end
@interface NSException : NSObject
@property (readonly) NSString *reason;
@end
@interface NSError : NSObject
@end
void NSLog(NSString *format, ...);
