# Object-Oriented Programming

- Encapsulation is the ability to hide or protect selected values from unauthorized access.
- Class variables are shared by all objects of a class.
- Instance variables belong to individual objects.
- Class variables live in the class `__dict__`.
- Instance variables live in each object's `__dict__`.
- `__bases__` is the tuple of a class's direct superclasses.
- `issubclass(ClassOne, ClassTwo)` checks the inheritance relationship.
- Every class is considered a subclass of itself.
- To reuse a superclass constructor, Python requires an explicit call to it.
- `super().__init__(...)` lets you call the superclass without naming it directly.
- Class variables are inherited automatically.
- Inherited instance setup depends on calling the superclass constructor when needed.
- In an inheritance chain, a later definition overrides the same name from an earlier one.
- With multiple inheritance, Python checks matching classes from left to right.

Example: [examples/oop_inheritance.py](examples/oop_inheritance.py)
