#inheritance is a fundamental concept in object-oriented programmming that allows to inherit attributes and methods from another class.

#inheritance (single inheritance)
#parent class
class Car:
    def __init__(self,windows,doors,enginetype):
        self.windows=windows
        self.door=doors
        self.enginetype=enginetype

    def drive(self):
        print(f"The person will drive the {self.enginetype} car ")

car1=Car(4,5,"petrol")
car1.drive()

class Tesla(Car):  #inheriting from the class "Car"
    def __init__(self,windows,doors,enginetype,is_selfdriving):
        super().__init__(windows,doors,enginetype)                              #calling the init method from the parent class
        self.is_selfdriving=is_selfdriving

    def self_driving(self):
        print(f"Tesla supports  self driving: {self.is_selfdriving}")

tesla1=Tesla(4,5,"electric", True)
tesla1.self_driving()
tesla1.drive()


#multiple inheritance : when a class inherits from more than one base class
#Base class 1

class Animal:
    def __init__(self,name):
        self.name=name

    def speak(self):
        print("subclassses must implement this method")


##Base class2

class Pet:
    def __init__(self,owner):
        self.owner=owner


#derived class

class Dog(Animal,Pet):
    def __init__(self,name,owner):
        Animal.__init__(self,name)
        Pet.__init__(self,owner)

    def speak(self):
        return f"{self.name} says woof"

#create an object
dog=Dog("Buddy","nikki")
print(dog.speak())
print(f"Owner:{dog.owner}")






         

