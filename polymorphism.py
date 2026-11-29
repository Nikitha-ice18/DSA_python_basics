#polymorphism is a core concept in object oriented programming that allows objects of different classes to be treated as objects of a common superclass. It provides a way
#to perform a single action in different forms.Polymorphism is typically achieved through method overriding and interfaces

##MethoD Overriding
#method overriding allows a child class to provide a specific implementation of a method that is already defined in its parent class.

## Base class

class Animal:
    def speak(self):
        return "Sound of the animal"


##Derived class

class Dog(Animal):
    def speak(self):
        return "Woof"

##Derived class
class Cat(Animal):
    def speak(self):
        return "Meow!!"

## function that demostrates polymorphism
def animal_speak(animal):
    print(animal.speak())


dog=Dog()
cat=Cat()
print(dog.speak())
print(cat.speak())
animal_speak(dog)


##polymorphism with functions and methods
##base class

class Shape:
    def area(self):
        return"The area of the figure"

#derived class
class Rectangle(Shape):
    def __init__(self,width,height):
        self.width=width
        self.height=height

    def area(self):
        return self.width * self.height

## derived class2

class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius

    def area(self):
        return 3.14 *self.radius *self.radius

## function that demonstrates polymorphism

def print_area(shape):
    print(f"the area is {shape.area()}")


rectangle=Rectangle(4,5)
circle=Circle(3)
print_area(rectangle)

##polymorphism with abstract base classes
#Abstract are used to define common methods for a group of related objects. They can enforce that derived classes implement particular methods,promoting consistency
#across different implementations

from abc import ABC,abstractmethod

##define an abstract class
class Vehicle(ABC):
    @abstractmethod
    def start_engine(self):
        pass

# Derived class1
class Car(Vehicle):
    def start_engine(self):
        return "Car engine started"

# Derived class 2
class Motorcycle(Vehicle):
    def start_engine(self):
        return "Mototcycle engine started"

# Derived class 3
class Tractor(Vehicle):
    def start_engine(self):
        return "Tractor enginer has started"

## Function that demonstrates polymorphism

def start_vehicle(vehicle):
    print(vehicle.start_engine())


## create objects of car and motorcycle

car= Car()
motorcycle=Motorcycle()
tractor = Tractor()
start_vehicle(car)
start_vehicle(motorcycle)
start_vehicle(tractor)

##conclusion 
'''
Polymorphism is a powerful feature of OOP that allows for flexibility and integration in code design. It enables a single function to handle objects of different classes, each
with its own implementation of a method. By understanding and applying polymorphism, you can create more extensible and maintainable obejct-oriented programs.
'''
