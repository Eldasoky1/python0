'''
Design and implement a University Management System using object-oriented programming (OOP) principles in Python.

The system should define an abstract class “Person” with attributes “name” and “ID”, along with a get_details() method that must be implemented by all derived classes.

There are three derived classes:
- “Professor” with an additional attribute “department” (e.g., Math, Physics).
- “Student” with an additional attribute “major” (e.g., Computer Science, Biology).
- “Staff” with an additional attribute “position” (e.g., Librarian, Accountant).

A “UniversitySystem” class should manage a list variable called “people” to store professors, students, and staff. The class should implement multiple versions of the add_person() method: one version for each type using the multipledispatch library.

It should also include a display_people() method that prints the details of all people in the system.

Create instances of each type, add them to the system, and display their information.
'''
from multipledispatch import dispatch
from abc import ABC, abstractmethod
class person(ABC):
    def __init__(self,name,ID):
        self.name = name
        self.ID = ID
    @abstractmethod
    def get_details(self):
        pass
class Professor(person):
    def __init__(self, name, ID, department):
        super().__init__(name, ID)
        self.department = department
    def get_details(self):
        return f'Professor Name: {self.name}, ID: {self.ID}, Department: {self.department}'
class Student(person):
    def __init__(self, name, ID, major):
        super().__init__(name, ID)
        self.major = major
    def get_details(self):
        return f'Student Name: {self.name}, ID: {self.ID}, Major: {self.major}'
class Staff(person):
    def __init__(self,name,ID,position):
        super().__init__(name, ID)
        self.position = position
    def get_details(self):
        return f'Staff Name: {self.name}, ID: {self.ID}, Position: {self.position}'
class UniversitySystem:
    def __init__(self):
        self.people =[]
    @dispatch(Professor)
    def add_person(self, person):
        self.people.append(person)
    @dispatch(Student)
    def add_person(self, person):
        self.people.append(person)
    @dispatch(Staff)
    def add_person(self, person):
        self.people.append(person)  
    def get_details(self):
        for person in self.people:
            print(person.get_details())
# Create instances of each type
professor1 = Professor("Dr. Smith", "P001", "Mathematics")
professor2 = Professor("Dr. Johnson", "P002", "Physics")
student1 = Student("Alice", "S001", "Computer Science")
student2 = Student("Bob", "S002", "Biology")
staff1 = Staff("Mr. Brown", "ST001", "Librarian")
staff2 = Staff("Ms. Green", "ST002", "Accountant")
# Create a UniversitySystem instance
university_system = UniversitySystem()
# Add people to the system
university_system.add_person(professor1)
university_system.add_person(professor2)
university_system.add_person(student1)
university_system.add_person(student2)
university_system.add_person(staff1)
university_system.add_person(staff2)
# Display all people in the system
university_system.get_details()
#end question 1
'''
question 2
Write a python program that defines a Shape class (abstract) that contain the
blueprint for geometric shapes. It contains color attribute and functions such as
Area () & Perimeter ( ). Third function Describe ( ) to print the color. Two classes
Rectangle and Circle inherit Shape however Rectangle class has its attribute (width
and height) while Circle Class has radius. Each class has a Detail( ) function that can
print the attributes of each object. Initialize an object of each class with initial
attribute and print the area and perimeter and the attributes of each.

'''
class shape(ABC):
    def __init__(self,color):
        self.color = color
    @abstractmethod
    def area(self):
        pass
    @abstractmethod
    def perimeter(self):
        pass
    def describe(self):
        return f'This shape is {self.__class__.__name__}  and its color is {self.color}'
class Rectangle(shape):
    def __init__(self, color, width, height):
        super().__init__(color)
        self.width = width
        self.height = height
    def area(self):
        return self.width * self.height
    def perimeter(self):
        return 2 * (self.width + self.height)
    def detail(self):
        return f'Rectangle: Width = {self.width}, Height = {self.height}'
class Circle(shape):
    def __init__(self, color, radius):
        super().__init__(color)
        self.radius = radius
    def area(self):
        return 3.14 * self.radius ** 2
    def perimeter(self):
        return 2 * 3.14 * self.radius
    def detail(self):
        return f'Circle: Radius = {self.radius}'
# Create instances of each class
rectangle = Rectangle("Red", 5, 10)
circle = Circle("Blue", 7)
# Print area and perimeter of each shape
print(f'Rectangle Area: {rectangle.area()}')
print(f'Rectangle Perimeter: {rectangle.perimeter()}')
print(rectangle.detail())
print(rectangle.describe())
print(f'Circle Area: {circle.area()}')
print(f'Circle Perimeter: {circle.perimeter()}')
print(circle.detail())
print(circle.describe())