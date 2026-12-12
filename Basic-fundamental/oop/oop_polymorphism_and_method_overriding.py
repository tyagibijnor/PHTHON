"""
Python OOP: Polymorphism, Method Overriding, and Related Concepts
=================================================================

Suggested learning-lab filename:
    oop_polymorphism_and_method_overriding.py

Purpose
-------
A beginner-friendly, runnable reference covering:
- Polymorphism and method overriding
- Inheritance and the super() function
- Abstract classes and abstract methods
- Encapsulation and name-mangled attributes
- Operator overloading (special / dunder methods)
- Multiple inheritance and Method Resolution Order (MRO)
- Static-method and class-method overriding
- Duck typing
- Composition (has-a relationship)
- Constructor overriding
- A note about method overloading in Python

Run:
    python oop_polymorphism_and_method_overriding.py

No third-party packages are required.
"""

from abc import ABC, abstractmethod


# ---------------------------------------------------------------------------
# 1. POLYMORPHISM THROUGH METHOD OVERRIDING
# ---------------------------------------------------------------------------
# Polymorphism means "many forms". Different classes can provide their own
# implementation of a method with the same name.
#
# Here, Parent and Child both have show(), but each implementation behaves
# differently. The method selected depends on the object's actual class.


class Parent:
    """A simple parent class."""

    def show(self):
        """Display a message from the parent class."""
        print("This is the parent class method.")


class Child(Parent):
    """Child inherits from Parent and overrides show()."""

    def show(self):
        """Replace the inherited show() behavior."""
        print("This is the child class method.")


# ---------------------------------------------------------------------------
# 2. METHOD OVERRIDING WITH super()
# ---------------------------------------------------------------------------
# super() gives access to the next implementation in the Method Resolution
# Order (MRO). In simple single inheritance, this is commonly the parent class.
# It lets a child extend parent behavior instead of replacing it completely.


class Base:
    """Base class with shared behavior."""

    def show(self):
        print("This is the base class method.")


class Derived(Base):
    """Derived class extends the base implementation."""

    def show(self):
        super().show()
        print("This is the derived class method.")


# ---------------------------------------------------------------------------
# 3. CONSTRUCTOR (__init__) OVERRIDING WITH super()
# ---------------------------------------------------------------------------
# A child class can define its own __init__(). Call super().__init__() when
# the parent initialization is also required.


class Employee:
    """Stores common employee information."""

    def __init__(self, name: str):
        self.name = name

    def describe(self):
        print(f"Employee name: {self.name}")


class Developer(Employee):
    """Employee specialization with an additional skill."""

    def __init__(self, name: str, programming_language: str):
        super().__init__(name)
        self.programming_language = programming_language

    def describe(self):
        super().describe()
        print(f"Programming language: {self.programming_language}")


# ---------------------------------------------------------------------------
# 4. ABSTRACT CLASS AND ABSTRACT METHOD
# ---------------------------------------------------------------------------
# An abstract class defines a common contract. It cannot be instantiated while
# it still has unimplemented abstract methods. Concrete subclasses must
# implement those methods.


class Shape(ABC):
    """Abstract base class for shapes."""

    @abstractmethod
    def area(self) -> float:
        """Return the area of the shape."""
        raise NotImplementedError


class Rectangle(Shape):
    """Concrete Shape implementation."""

    def __init__(self, width: float, height: float):
        if width <= 0 or height <= 0:
            raise ValueError("Width and height must be greater than zero.")

        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height


class Circle(Shape):
    """Another concrete Shape implementation."""

    def __init__(self, radius: float):
        if radius <= 0:
            raise ValueError("Radius must be greater than zero.")

        self.radius = radius

    def area(self) -> float:
        return 3.14159 * self.radius**2


# ---------------------------------------------------------------------------
# 5. ENCAPSULATION AND METHOD OVERRIDING
# ---------------------------------------------------------------------------
# Encapsulation groups data and behavior inside a class.
#
# Python does not enforce truly private instance attributes. A double
# underscore triggers name mangling, which helps avoid accidental name clashes.
# Use methods/properties to expose controlled access to internal data.


class Encapsulated:
    """Demonstrates name mangling and a public getter."""

    def __init__(self):
        self.__private_value = "Stored inside the parent class"

    def get_private_value(self) -> str:
        return self.__private_value


class SubEncapsulated(Encapsulated):
    """Overrides the getter while reusing the parent's implementation."""

    def get_private_value(self) -> str:
        parent_value = super().get_private_value()
        return f"Overridden method: {parent_value}"


# ---------------------------------------------------------------------------
# 6. OPERATOR OVERLOADING
# ---------------------------------------------------------------------------
# Operator overloading lets user-defined objects work with operators such as
# + or ==. Python uses special methods (also called dunder methods).
#
# __add__ implements + and __str__ provides a readable string representation.


class Vector:
    """A two-dimensional vector supporting addition."""

    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented

        return Vector(self.x + other.x, self.y + other.y)

    def __str__(self) -> str:
        return f"Vector({self.x}, {self.y})"

    def __repr__(self) -> str:
        return f"Vector(x={self.x!r}, y={self.y!r})"

    def __eq__(self, other) -> bool:
        if not isinstance(other, Vector):
            return NotImplemented

        return self.x == other.x and self.y == other.y


# ---------------------------------------------------------------------------
# 7. POLYMORPHISM THROUGH INHERITANCE
# ---------------------------------------------------------------------------
# A common interface (sound()) can have different implementations in child
# classes. A caller can use the same method without checking the exact type.


class Animal:
    def sound(self) -> str:
        return "Some generic animal sound"


class Dog(Animal):
    def sound(self) -> str:
        return "Bark"


class Cat(Animal):
    def sound(self) -> str:
        return "Meow"


# ---------------------------------------------------------------------------
# 8. DUCK TYPING
# ---------------------------------------------------------------------------
# Python often focuses on what an object can do rather than its declared type.
# If an object provides the required method, it can be used by this function.
# The classes below do not need to inherit from a common parent class.


class EmailNotification:
    def send(self, message: str) -> None:
        print(f"Email sent: {message}")


class SMSNotification:
    def send(self, message: str) -> None:
        print(f"SMS sent: {message}")


def send_notification(notification, message: str) -> None:
    """Works with any object that provides a compatible send() method."""
    notification.send(message)


# ---------------------------------------------------------------------------
# 9. MULTIPLE INHERITANCE AND METHOD RESOLUTION ORDER (MRO)
# ---------------------------------------------------------------------------
# A class can inherit from more than one parent. If multiple parents define
# the same method, Python follows the class's MRO to decide which one is used.
# C(A, B) checks C first, then A, then B, then their ancestors (C3 MRO).


class A:
    def show(self):
        return "Class A method"


class B:
    def show(self):
        return "Class B method"


class C(A, B):
    pass


# ---------------------------------------------------------------------------
# 10. STATIC-METHOD OVERRIDING
# ---------------------------------------------------------------------------
# A static method does not receive self or cls automatically. A subclass can
# define a static method with the same name, hiding the inherited version when
# accessed through the subclass.


class StaticBase:
    @staticmethod
    def greet() -> str:
        return "Hello from StaticBase"


class StaticDerived(StaticBase):
    @staticmethod
    def greet() -> str:
        return "Hello from StaticDerived"


# ---------------------------------------------------------------------------
# 11. CLASS-METHOD OVERRIDING
# ---------------------------------------------------------------------------
# A class method receives the class (cls) as its first argument. When called
# through a subclass, cls refers to that subclass.


class ClassBase:
    @classmethod
    def greet(cls) -> str:
        return f"Hello from {cls.__name__}"


class ClassDerived(ClassBase):
    @classmethod
    def greet(cls) -> str:
        return f"Hello from {cls.__name__} (overridden)"


# ---------------------------------------------------------------------------
# 12. COMPOSITION (HAS-A RELATIONSHIP)
# ---------------------------------------------------------------------------
# Inheritance models an "is-a" relationship. Composition models a "has-a"
# relationship: one object contains or uses another object.


class Engine:
    def start(self) -> str:
        return "Engine started"


class Car:
    def __init__(self, engine: Engine):
        self.engine = engine

    def start(self) -> str:
        return self.engine.start()


# ---------------------------------------------------------------------------
# 13. METHOD OVERLOADING: IMPORTANT PYTHON NOTE
# ---------------------------------------------------------------------------
# In languages such as Java, method overloading commonly means defining
# multiple methods with the same name but different parameter signatures.
# Python does not support that style directly: a later definition replaces an
# earlier one. Use default arguments, *args/**kwargs, or singledispatch when
# appropriate. Example using a default argument:


class Greeter:
    def greet(self, name: str = "there") -> str:
        return f"Hello, {name}!"


# ---------------------------------------------------------------------------
# 14. RUN ALL EXAMPLES
# ---------------------------------------------------------------------------


def main() -> None:
    print("\n1. POLYMORPHISM THROUGH METHOD OVERRIDING")
    parent = Parent()
    child = Child()
    parent.show()
    child.show()

    print("\n2. METHOD OVERRIDING WITH super()")
    derived = Derived()
    derived.show()

    print("\n3. CONSTRUCTOR OVERRIDING")
    developer = Developer("Nav", "Python")
    developer.describe()

    print("\n4. ABSTRACT CLASS AND METHOD")
    shapes: list[Shape] = [Rectangle(4, 5), Circle(3)]
    for shape in shapes:
        print(f"{type(shape).__name__} area: {shape.area():.2f}")

    print("\n5. ENCAPSULATION AND METHOD OVERRIDING")
    encapsulated = SubEncapsulated()
    print(encapsulated.get_private_value())

    print("\n6. OPERATOR OVERLOADING")
    vector_one = Vector(2, 3)
    vector_two = Vector(4, 5)
    vector_total = vector_one + vector_two
    print(f"Addition result: {vector_total}")
    print(f"Vectors equal: {vector_one == vector_two}")

    print("\n7. POLYMORPHISM THROUGH INHERITANCE")
    animals: list[Animal] = [Animal(), Dog(), Cat()]
    for animal in animals:
        print(f"{type(animal).__name__}: {animal.sound()}")

    print("\n8. DUCK TYPING")
    send_notification(EmailNotification(), "Your report is ready.")
    send_notification(SMSNotification(), "Your code review is complete.")

    print("\n9. MULTIPLE INHERITANCE AND MRO")
    combined = C()
    print(combined.show())
    print("MRO:", " -> ".join(cls.__name__ for cls in C.__mro__))

    print("\n10. STATIC-METHOD OVERRIDING")
    print(StaticBase.greet())
    print(StaticDerived.greet())

    print("\n11. CLASS-METHOD OVERRIDING")
    print(ClassBase.greet())
    print(ClassDerived.greet())

    print("\n12. COMPOSITION")
    car = Car(Engine())
    print(car.start())

    print("\n13. DEFAULT ARGUMENT AS A SIMPLE OVERLOADING ALTERNATIVE")
    greeter = Greeter()
    print(greeter.greet())
    print(greeter.greet("Nav"))


if __name__ == "__main__":
    main()