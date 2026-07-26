# Part 3 -- Polymorphism

Polymorphism ("many forms") means that the same operation -- typically a method call or a built-in function -- behaves differently depending on the actual type of object it is applied to. It is what lets you write generic code like for shape in shapes: shape.area() without caring whether each shape is a Circle, Square, or Triangle.

## 3.1 Polymorphism via Method Overriding (Inheritance-Based)

If several subclasses override the same method name inherited from a common base class, calling that method on any of them "just works" -- each object responds in its own way.

```python
class Shape:
    def area(self):
        raise NotImplementedError("Subclasses must implement area()")

    def describe(self):
        return f"{type(self).__name__} has area {self.area():.2f}"

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius ** 2

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height

shapes = [Circle(4), Rectangle(3, 5), Triangle(6, 2)]
for shp in shapes:
    print(shp.describe())    # same method call, different behaviour per object
```

**Output:**
```
Circle has area 50.27
Rectangle has area 15.00
Triangle has area 6.00
```

**Output explanation:** The loop calls `shp.describe()` identically for every object, yet each prints a different area calculation, because `area()` is resolved dynamically at runtime based on the object's actual class -- this is sometimes called dynamic dispatch. The calling code (the loop) does not need an if/elif chain checking types; each object "knows how" to compute its own area.

> **Best practice:** Whenever you find yourself writing `if isinstance(obj, TypeA): ... elif isinstance(obj, TypeB): ...` to decide behaviour, consider whether polymorphism (an overridden method) would eliminate the branching entirely.

---

## 3.2 Duck Typing

Python does not require objects to share a common base class to be treated polymorphically -- it uses duck typing: "If it walks like a duck and quacks like a duck, it's a duck." If an object has the method you're about to call, Python doesn't care what class it belongs to.

```python
class Duck:
    def sound(self):
        return "Quack!"

class Human:
    def sound(self):
        return "I'm imitating a duck: Quack!"

class Robot:
    def sound(self):
        return "BEEP-QUACK-BEEP"

def make_it_quack(entity):
    # no isinstance() check at all -- we just trust that .sound() exists
    print(entity.sound())

for e in (Duck(), Human(), Robot()):
    make_it_quack(e)
```

**Output:**
```
Quack!
I'm imitating a duck: Quack!
BEEP-QUACK-BEEP
```

**Output explanation:** `Duck`, `Human`, and `Robot` share no common parent class, yet `make_it_quack()` works identically for all three, because Python only checks -- at the moment the call happens -- whether `entity.sound` exists and is callable. This is fundamentally different from statically-typed languages like Java, which usually require a shared interface.

> **Note:** Duck typing trades compile-time safety for flexibility. If `entity` lacks a `.sound()` method, the error (`AttributeError`) only appears at runtime, exactly where the call is made -- not earlier.

---

## 3.3 Polymorphism with Built-in Functions

Many built-in functions and operators are polymorphic by design -- they behave sensibly across many types because each type defines its own version of the underlying behaviour.

```python
# len() works polymorphically across very different types
print(len("hello"))          # str
print(len([1, 2, 3, 4]))     # list
print(len({"a": 1, "b": 2})) # dict

# The + operator is polymorphic too
print(2 + 3)                 # numeric addition
print("Data" + "Science")    # string concatenation
print([1, 2] + [3, 4])       # list concatenation
```

**Output:**
```
5
4
2
5
DataScience
[1, 2, 3, 4]
```

---

```python
# You can make YOUR class support built-ins too, by implementing the matching
# dunder (magic) method -- here, __len__ makes len() work on a custom class.

class Playlist:
    def __init__(self, songs):
        self.songs = songs

    def __len__(self):
        return len(self.songs)

    def __str__(self):
        return f"Playlist({len(self.songs)} songs)"

p = Playlist(["Song A", "Song B", "Song C"])
print(len(p))     # dispatches to Playlist.__len__
print(p)          # dispatches to Playlist.__str__ (used by print())
```

**Output:**
```
3
Playlist(3 songs)
```

**Output explanation:** `len(p)` does not know anything about `Playlist` specifically -- it simply calls `p.__len__()` under the hood. Because we defined that method, our custom class integrates seamlessly with a built-in function, exactly the same way lists and strings do. This is the mechanism that makes built-in polymorphism possible in Python.

If we inspect `p` using `dir(p)`:
```python
>>> dir(p)
['__class__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__le__', '__len__', '__lt__', '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__', '__weakref__', 'songs']
```

---

## Real-world Analogy

Think of a universal remote's "power" button. Pressing it sends the same signal regardless of which appliance you point it at, but a TV turns its screen on, an AC starts cooling, and a speaker powers up its amplifier -- one interface, many device-specific behaviours. That is exactly what `describe()`, `sound()`, and `len()` are doing above.
