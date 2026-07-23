# Part 3 -- Polymorphism
Polymorphism ("many forms") means that the same operation -- typically a method call or a built-in function -- behaves differently depending on the actual type of object it is applied to. It is what lets you write generic code like for shape in shapes: shape.area() without caring whether each shape is a Circle, Square, or Triangle.

## 3.1 Polymorphism via Method Overriding (Inheritance-Based)
If several subclasses override the same method name inherited from a common base class, calling that method on any of them "just works" -- each object responds in its own way.

## 3.2 Duck Typing
Python does not require objects to share a common base class to be treated polymorphically -- it uses duck typing: "If it walks like a duck and quacks like a duck, it's a duck." If an object has the method you're about to call, Python doesn't care what class it belongs to.
