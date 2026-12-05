###Encapsulation is the concept of wrapping data(variables) and methods(functions) together as single unit. It restricts direct acces to some 
###of the object's components, which is a means of preventing accidental interference and misuse of the data.

#encapsulation with getter and setter methods
##Public, Private and Protected Access Modifiers
'''
class Person:
    def __init__(self, name,age,gender):
        self.__name=name  #private variable
        self.__age=age    #private variable
        self.gender=gender

def get_name(person):
    return person.__name   # it cannot be accessed directly because it is private variable

person=Person("John",25,"Male")
get_name(person)  #John
'''

class Person1:
    def __init__(self,name,age):
        self.name=name 
        self.__age=age

    def get_age(self):   
        return self.__age


p1=Person1("John",25)
print(p1.name)  #John
#print(p1.__age)  #AttributeError: 'Person1' object has no attribute '__age'
print(p1.get_age())  #25

## To modify a private property, you can create a setter method.
##The setter method can also validate the value before setting it

class Person2:
    def __init__(self,name,age):
        self.name=name
        self.__age=age

    def get_age(self):
        return self.__age

    def set_age(self,age):
        if age>0:
            self.__age=age
        else:
            print("Age cannot be negative")


print("Before setting the age using setter method")
p2=Person2("Tony",34)
print(p2.get_age()) #34

print("After setting the age using setter method")
p2.set_age(45)
print(p2.get_age()) #45


#USEs of Encapsulation 
'''
Data Protection: Prevents accidental modification of data
Validation: You can validate data before setting it
Flexibility: Internal implementation can change without affecting external code
Control: You have full control over how data is accessed and modified
'''

##Another example

class Student:
    def __init__(self,name):
        self.name=name
        self.__grade=0

    def set_grade(self,grade):
        if 0<=grade<=100:
            self.__grade=grade
        else:
            print("Invalid grade. Must be between 0 and 100.")

    def get_grade(self):
        return self.__grade

    def get_status(self):
        if self.__grade>=60:
            return "Pass"
        else:
            return "Fail"


student=Student("alex")
student.set_grade(85)
print(student.get_grade())
print(student.get_status())

##Private methods
class Calculator:
    def __init__(self):
        self.result=0

    def __validate(self,num):
        if not isinstance(num, (int,float)):
            return False
        return True

    def add(self, num):
        if self.__validate(num):
            self.result+=num
        else:
            print("Invalid number")

calc=Calculator()
calc.add(10)
calc.add(5)
print(calc.result)

##NoTE: Double underscores do not provide absolute security,python uses name mangling to avoid accidental access.
