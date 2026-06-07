
# Types of Comments
# 1. single line coments -> this is single line comment
# 2. multiline comment 
"""this is multiline comments""" 

# Variables in python
name = "Aakash"
age = 21
# $role = "AI Frontend Engineer" #wrong variable convention
_love = "Radha Rani"
test123 = 100

# Naming conventions - https://www.freecodecamp.org/news/programming-naming-conventions-explained/
# 1. camelCase - sheryiansSchool
# 2. PascalCase - SheryiansSchool
# 3. snake_case - sheryians_school


# Data Types
# 1. Numbers - Integer, FLoat, Complex 
# 2. Strings
# 3. Boolean

# Strings and type Conversion

# 1. String indexing
name = "Aakash"
print(name[0])
print(name[-1])

# 2. String slicing 
name = "Aakash"
print(name[0:2]) # last index will be excluded like 2 so it is considerd 1
print(name[0:1:2])
print(name[1:4:1])

# 3. Type Conversion
# - int() float() str() bool(),complex(),list(),tuple(),set(),dict(),bool()

# a = 10
# a = str(a)
# print(type(a))

# true = 1
# true = bool(true)
# print(true)

# 4. Types of TypeConversion 

# 1. Implicit - automatic conversion by python interpreter
a = 12
print(a / 2) #6.0


# 2. Explicit - done by developer 
# a = 10
# a = str(a)
# print(type(a))

# falsy values --> All these values are falsy remaining will be converted to True.
#  0
#  0.0 
#  False 
#  “”
#  []
#  {}
#  ()

# I/O features
# name = input("Enter your name!")
# print(f"Hello, {name}, welcome to the world of python Programming")

# operators - are used to perform some operations & calculations
# 1. Arithmetic operators - + , - , * , / , // , % , **
# 2. Assignment operatos - =, +=,-=,*=,/=,//=,%=,**=
# 3. comparison operators - ==,!=,>=,<=,<,>
# 4. Logical operators - &&, ||, !

# Conditional statements - if elif else

# Loops - for loop
for i in range(1,10):
    print(i)

name = "Aakash"
for i in range(len(name)):
    print(name[i])

name = "Aakash"
for char in name:
    print(char)

# break and continue

for i in range(10):
    if i == 5:
        continue # skip the iteration
    if i == 7:
        break # exit the loop
    print(i)

num = 10
while(num > 0):
    print(num)
    num -= 1;


#  functions 
def greet(name): # name is parameters
    print(f"Hello, {name},welcome to the wolrd of python programming")
    
greet("Aakash Saha") # passing in parameters that is "arguments"

# type of arguments
def add(a,b):
    return a + b
    
print(add(10,20))

def introduce(name,age):
    print(f"hello, {name} and my age is {age}")
    
introduce(age=21, name="Aakash saha")

def greet(name = "Aakash saha"):
    print(f"Hello, {name}")
    
greet()
greet("Radha rani")

# Data structures - are used to store, orgranize and manipulate data efficiently

# 1. List - just like array
# - mutable, allow duplicates, maintain insertion order, and support heterogeneous elements.
fruits = ["apple","banana","cherry"]
numbers = [10,20,30,40]
numbers[1] = 99

# list methods
numbers.append(100) # added at the end
numbers.insert(2,15) # inserts at index 2
numbers.extend(20,25,30) #add multiple elements at the end
numbers.remove(30) # remove first occurrence of 5
# popped_item = 


# OOPs - Object Oriented Programming
# 1. Class - blueprint for creating objects
# 2 . Object - instance of a class
# 3. Inheritance - mechanism to create a new class from an existing class
#4 . Polymorphism - ability of an object to take many forms
# 5. Encapsulation - bundling data and methods that operate on that data within a
# 6. Abstraction - hiding internal details and showing only functionality to the user

class Addition:
    def __init__(self,a,b):
        print(a + b)
        
obj = Addition(12,12)
print(type(obj))


class Animal:
    species = "Dog" # Attributes
    
    def make_sound(self):
        print("Bark!")
        

# Accessing attributes and methods
class Animal:
    type = "Cat" # Attributes
    
    def sound(self): # method
        print("Meow!")
        
# Directly accessing attribute and method in the class
print(Animal().type) # Access Attribute
Animal().sound() # call method




class Fruit:
    name = "Apple"
    
# Creating an Object
f = Fruit()
print(type(f))

# Accessing the Attribute
print(f.name)


### constructor in python
# - constructor is a special method that is automatically called when an object of a class is created. It is used to initialize the attributes of the class.
# - In python, the constructor is defined using the __init__ method. It takes self as the first parameter, which refers to the instance of the class being created. We can also pass additional parameters to the constructor to initialize the attributes of the class.

class Car:
    wheels = 4 # class Attribute
    
    def __init__(self,color):
        self.color = color # instance attribute


### Types of methods in python
# 1. Instance method - operates on the instance of the class and can access both instance and class attributes.

class MyClass:
    def instance_method(self):
        print("This is an instance method")
        

# 2. Class method - operates on the class itself and can only access class attributes.

class MyClass:
    @classmethod
    def class_method(cls):
        print("This is a class method")


# 3. Static method - does not operate on either the instance or the class and cannot access any attributes.

class MyClass:
    @staticmethod
    def static_method():
        print("this is a static method")


# Inheritance in python
class Parent:
    def parent_method(self):
        print("This is a method in the parent class")

class Child(Parent):
    def child_method(self):
        print("This is a method in the child class")

inherit = Child();

print(inherit.parent_method())

# constructor in inheritance

class Parent:
    def __init__(self,name):
        self.name = name

class Child(Parent):
    def __init__(self,name,age):
        super().__init__(name) # calling the parent constructor
        self.age = age

    def display(self):
        print(f"My name is {self.name} and my age is {self.age}")

child = Child("Aakash",21)
print(child.name)
print(child.age)

class Parent:
    def __init__(self,name):
        self.name = name
        
class Child(Parent):
    def display(self):
        print(f"my name is {self.name}")
        
child = Child("Aakash")
print(child.display())


# Types of Inheritance
# 1. Single Inheritance - when a child class inherits from a single parent class.
class Parent:
    def parent_method(self):
        print("This is a method in the parent class")
class Child(Parent):
    def child_method(self):
        print("This is a method in the child class")

# 2. Multiple Inheritance - when a child class inherits from multiple parent classes.
class Parent1:
    def method1(self):
        print("This is method 1 in parent 1")

class Parent2:
    def method2(self):
        print("This is method 2 in parent 2")

class Child(Parent1, Parent2):
    def child_method(self):
        print("This is a method in the child class")

#3. Multilevel Inheritance - when a child class inherits from a parent class, which in turn inherits from another parent class.
class GrandParent:
    def grandparent_method(self):
        print("This is a method in the grandparent class")

class Parent(GrandParent):
    def parent_method(self):
        print("This is a method in the parent class")

class Child(Parent):
    def child_method(self):
        print("This is a method in the child class")

# polymorphism in python 
# - Polymorphism is the ability of an object to take many forms. In python, polymorphism can be achieved through method overloading and method overriding.
# 1. method overloading - when a class has multiple methods with the same name but different parameters.
# 2. method overriding - when a child class provides a specific implementation of a method that is already defined in its parent class.
# - method overloading known a s compile time polymorphism and method overriding is known as runtime polymorphism.

class MyClass:
    def method(self, a=None, b=None):
        if a is not None and b is not None:
            print(f"Method with two parameters: {a}, {b}")
        elif a is not None:
            print(f"Method with one parameter: {a}")
        else:
            print("Method with no parameters")

Object = MyClass()
Object.method() # Method with no parameters
Object.method(5) # Method with one parameter
Object.method(5, 10) # Method with two parameters


# method overriding
class Parent:
    def method(self):
        print("This is a method in the parent class")

class Child(Parent):
    def method(self):
        print("This is a method in the child class")

parent = Parent()
child = Child()
parent.method() # This is a method in the parent class
child.method() # This is a method in the child class


class Animal:
    def sound(self):
        print("Animal makes a sound")
        
class Dog(Animal):
    def sound(self):
        print("Dog barks")
        
animal = Animal()
dog = Dog()
animal.sound()
dog.sound()


# Encapsulation in python
# - Encapsulation is the bundling of data and methods that operate on that data within a single unit, such as a class. 
# In python, encapsulation can be achieved through the use of access modifiers, which determine the visibility of class members (attributes and methods).

class Demo:
    def __init__(self):
        self.name = "Aakash saha" #public
        self._age = 21  #protected 
        self.__salary = "1 lakh" #private
        
    def show(self):
        print("Inside the class:")
        print("public:",self.name)
        print("Protected:",self._age)
        print("Private:",self.__salary)


# Abstraction

from abc import ABC,abstractmethod

class Animal(ABC): # Abstract class
    @abstractmethod
    def make_sound(self): #Abstract method
        pass
    
class Dog(Animal):
    def make_sound(self):
        print("Dog says Woof!")
        
class Cat(Animal):
    def make_sound(self):
        print("Cat says Meow!")
    
# dunder methods --> __init__

# Decorator
def my_decorator(func):
    def wrapper():
        print("Something before the function runs.")
        func()
        print("Something after the function runs.")
    return wrapper
    
@my_decorator
def say_Hello():
    print("Hello!")

say_Hello()

# argss & kwargs
def fun(*args,**kwargs):
    print("Args:",args)
    print("Kwargs:",kwargs)
    
fun(1,2,3,name="Aakash saha",age = 21)

# ans:
    # Args: (1, 2, 3)
    #Kwargs: {'name': 'Aakash saha', 'age': 21}

labels = ["Even" if x % 2 == 0 else "Odd" for x in range(5)]
print(labels)

evens = {x:x*x for x in range(10) if x % 2 == 0}
print(evens)

set_evens = {x*x for x in range(10) if x % 2 == 0}
print(set_evens)

# lambda function - inline function
square = lambda x: x*x
print(square(4))

check_even = lambda x: "Even" if x % 2 == 0 else "Odd" 
print(check_even(7))

# map - Transform data
numbers = [1,2,3,4]
doubled = map(lambda x: x*2,numbers)
print(list(doubled))

# filter
numbers = [1,2,3,4]
doubled = filter(lambda x: x % 2 == 0,numbers)
print(list(doubled))

# modules 
import math
print(math.sqrt(4))

