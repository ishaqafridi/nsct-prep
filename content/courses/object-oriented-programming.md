Object Oriented Programming questions test whether you can predict what an object will do and judge whether a design will survive change. Expect short C++ or Java classes, and scenarios asking which relationship or structure fits. If you revise only two topics, choose **dynamic dispatch** and **composition versus inheritance**.

## Static type and dynamic type

Take this C++ code:

```cpp
class Account {
public:
    void label()         { cout << "Account "; }
    virtual void fee()   { cout << "0 "; }
};
class Business : public Account {
public:
    void label()         { cout << "Business "; }
    void fee() override  { cout << "500 "; }
};

Account *a = new Business();
a->label();   // Account
a->fee();     // 500
```

The pointer has static type `Account`, but it points to a `Business` object. A normal function is chosen from the **static** type, so `label()` prints `Account`. A virtual function is chosen from the **actual object**, so `fee()` prints `500`. In Java, ordinary instance methods behave like virtual functions by default.

Overloading is different again. The compiler picks the overloaded version from the declared types of the arguments. With `show(Object)` and `show(String)`, calling `show(o)` where `Object o = "hi"` selects `show(Object)`.

## Construction and destruction order

Base constructors run first, then the derived constructor. Destructors run in the reverse order. This leads to a common defect:

> If you delete a derived object through a base pointer and the base destructor is not `virtual`, the behaviour is undefined. In practice the derived part is usually not cleaned up.

Rule to remember: a class meant to be used through a base pointer needs a virtual destructor.

## Relationships between classes

| Relationship | Meaning | Example |
|---|---|---|
| Inheritance | is a | A savings account is an account |
| Composition | owns; the part dies with the whole | An order and its order lines |
| Aggregation | has, but the part lives on | A department and its lecturers |
| Association | uses or knows | A student and a library |

To separate composition from aggregation, ask: *if I delete the whole, should the part disappear?* Delete an order and its lines are meaningless. Close a department and the lecturers still exist.

## Prefer composition when "is a" is not true

Suppose a developer writes `class Stack extends ArrayList`. It saves a few lines, but every `ArrayList` method becomes public on the stack, so any caller can remove an item from the middle. The class no longer guarantees last in, first out. Holding a private list inside `Stack` and exposing only `push`, `pop` and `peek` keeps the rule safe.

## Interfaces and change

Imagine a checkout that supports three payment methods through a long `if` chain. Each new method means editing and retesting the checkout. If the checkout depends on an interface, `PaymentMethod`, with one method `pay(amount)`, then a new option is a new class. The tested code stays closed to modification. When a question mentions "adding new types without changing existing code", look for the interface or polymorphism option.

An **abstract class** can hold shared state and partly finished behaviour. An **interface** describes a capability. Neither can be instantiated directly.

## Copying objects that own memory

A C++ class that holds a raw pointer gets a default copy constructor that copies only the address. Two objects then point to one block, and both destructors try to free it. The remedy is a proper copy constructor, assignment operator and destructor (the "rule of three"), or using `std::vector` or `std::string` so that no manual work is needed.

## Exceptions

```java
try {
    System.out.print("A ");
    int x = 10 / 0;
    System.out.print("B ");
} catch (ArithmeticException e) {
    System.out.print("C ");
} finally {
    System.out.print("D ");
}
```

The output is `A C D`. Control leaves the `try` block at the failing line, so `B` never prints, and `finally` runs whether or not something was thrown.

## Mistakes that cost marks

- Treating overloading and overriding as the same thing. Overloading changes the parameters; overriding replaces inherited behaviour.
- Expecting a static data member to be separate for each object. There is one copy for the whole class.
- Calling every "has" relationship composition.
- Thinking that private members are not inherited. They exist in the derived object but cannot be accessed by name.

## How to revise it

Pick one small system you know, such as a hostel mess or a bus booking desk. Draw five classes, label each relationship from the table above, then ask what would change if a new type were added. That exercise covers most of the Evaluate-level questions in this course.
