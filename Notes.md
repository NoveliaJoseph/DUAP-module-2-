# Notes

Please provide the topic and the text for your notes in the chat, and I will organize them here for you!

## Object-Oriented Programming (OOP)

### 1.1 Why Object-Oriented Programming?
Every program you have written so far in this course has almost certainly been procedural: a sequence of function calls operating on data that is passed around explicitly. This works well for small scripts, but as systems grow, two problems tend to appear:
* Data and the functions that operate on it drift apart. A student might be represented as a dictionary in one function and a tuple in another, and nothing enforces consistency.
* Related state and behaviour are scattered. To model something like a bank account — balance, owner, transaction history, deposit/withdraw rules — procedural code ends up passing the same five variables into every function.

Object-Oriented Programming (OOP) addresses this by bundling state (attributes) and behaviour (methods) into a single unit called an object, built from a blueprint called a class. This mirrors how we naturally think about real-world entities: a Car has attributes (colour, speed, fuel level) and behaviours (accelerate, brake, refuel).

| Procedural Programming | Object-Oriented Programming |
| :--- | :--- |
| Organized around functions | Organized around objects |
| Data is passed explicitly between functions | Data is encapsulated within objects |
| Reuse via function calls | Reuse via inheritance and composition |
| Harder to model complex, evolving domains | Naturally models real-world entities and relationships |
| Example: a `calculate_salary(emp)` function | Example: an `Employee` object with a `calculate_salary()` method |

> **Tip:** OOP is not "better" in every situation — for small scripts, procedural code is often simpler. OOP earns its complexity when a system has many interacting, stateful entities.

### 1.2 Classes and Objects — the Core Idea
* A **class** is a blueprint: it defines what attributes and methods every object built from it will have.
* An **object** (or instance) is a concrete realization of that blueprint, with its own actual attribute values.

Think of class `Car` as an architect's floor plan, and each `Car` object as an actual house built from that plan — same structure, different furniture.

### 1.3 The Constructor — `__init__`
An empty class isn't very useful. We need a way to give each object its own data the moment it is created. Python calls a special method named `__init__` automatically whenever `ClassName()` is executed — this is the constructor.

**Syntax:**
```python
class ClassName:
    def __init__(self, param1, param2):
        self.attribute1 = param1
        self.attribute2 = param2
```
* `self` refers to the object being created/operated on (see 1.6).
* Anything assigned to `self.x` inside `__init__` becomes an instance attribute — data that belongs to that specific object.

### 1.4 Class Attributes vs Instance Attributes
* **Instance attributes** belong to one specific object (set via `self.x = ...`, usually in `__init__`).
* **Class attributes** are defined directly in the class body and are shared by all instances unless an instance explicitly overrides them.

Class attributes are appropriate for data that is genuinely the same across every object -- a constant, a counter, a default configuration value.

### 1.5 Instance Methods and the `self` Keyword
A method is a function defined inside a class. Every instance method's first parameter is, by convention, named `self` -- it is a reference to the specific object the method was called on, and Python passes it automatically.

**Syntax:**
```python
class ClassName:
    def method_name(self, other_params):
        # use self.attribute to access/modify this object's data
        ...
```
Calling `obj.method(arg)` is exactly equivalent to `ClassName.method(obj, arg)` -- Python just hides this for you with the dot syntax.

### 1.6 Creating Multiple Objects and Attribute Binding
Because each call to the constructor runs `__init__` fresh, every object gets its own independent set of instance attributes -- this is called attribute binding. Changing one object's attribute never affects another's.

### 1.8 Method Invocation and the Object Lifecycle
The lifecycle of an object has three broad phases:
1. **Creation** -- `ClassName(...)` is called leading to Python allocating memory (`__new__`, rarely overridden), then `__init__` runs to initialize state.
2. **Usage** -- methods are invoked (`obj.method(...)`), attributes are read/written, for as long as the object is referenced.
3. **Destruction** -- once no references to the object remain, Python's garbage collector reclaims the memory. A `__del__` method, if defined, runs just before this (rarely used in application code; not guaranteed to run at a predictable time).

### 1.9 Built-in Functions for Working with Classes and Objects
Python ships with a set of built-in functions that let you introspect -- examine and manipulate -- objects and classes at runtime. These are essential for writing flexible, generic code (and for debugging).

| Function | Purpose |
| :--- | :--- |
| `type(obj)` | Returns the class of an object |
| `isinstance(obj, Cls)` | Checks if `obj` is an instance of `Cls` (or a subclass) |
| `issubclass(Sub, Base)` | Checks if `Sub` is a subclass of `Base` |
| `hasattr(obj, "name")` | Checks if `obj` has an attribute called "name" |
| `getattr(obj, "name", default)` | Retrieves an attribute by name (string) |
| `setattr(obj, "name", value)` | Sets an attribute by name (string) |
| `delattr(obj, "name")` | Deletes an attribute by name |
| `dir(obj)` | Lists all attributes/methods available on an object |
| `vars(obj)` | Returns the object's `__dict__` (writable attributes) |
| `id(obj)` | Returns the object's unique memory identifier |
