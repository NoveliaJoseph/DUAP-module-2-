Part 2 -- Inheritance
2.1 Motivation
Suppose we already have an Employee class. A Manager is also an employee, plus a few extra attributes/behaviours (e.g., a team to manage). Without inheritance, we would have to copy-paste every Employee attribute and method into Manager, and keep both in sync forever. Inheritance lets Manager reuse everything from Employee and only add or change what's different -- the classic "is-a" relationship (a Manager is an Employee).

Syntax:

```python
class Base:
    ...

class Derived(Base):   # Derived inherits from Base
    ...
```

2.2 Single, Multi-level, and Multiple Inheritance
Single inheritance: one child, one parent (class Manager(Employee) above).
Multi-level inheritance: a chain -- C inherits from B, which inherits from A.
Multiple inheritance: one child inherits from more than one parent simultaneously.

2.3 Method Overriding and super()
Overriding happens when a subclass defines a method with the same name as one in its parent -- the subclass version takes precedence for objects of that subclass. super() gives you a proxy to the parent class, so you can still call the original implementation from within the override (as seen above) rather than duplicating its logic.

Common mistake: Calling Employee.describe(self) directly instead of super().describe(). Both work for single inheritance, but super() correctly follows the MRO in multiple-inheritance hierarchies, while hardcoding the parent's name does not. Always prefer super().

2.4 Method Resolution Order (MRO)
When a class inherits from multiple parents, and several of them define the same method, Python needs a deterministic rule for which one runs. This is the MRO, computed using the C3 linearization algorithm. You can always inspect it with ClassName.__mro__ or ClassName.mro().
