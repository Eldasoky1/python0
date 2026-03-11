from abc import ABC, abstractmethod
from multipledispatch import dispatch

# Abstract base class
class Person(ABC):
    def __init__(self, name, id):
        self.name = name
        self.id = id
    
    @abstractmethod
    def get_details(self):
        pass

# Derived classes
class Professor(Person):
    def __init__(self, name, id, department):
        super().__init__(name, id)
        self.department = department
    
    def get_details(self):
        return f"Professor: {self.name}, ID: {self.id}, Department: {self.department}"

class Student(Person):
    def __init__(self, name, id, major):
        super().__init__(name, id)
        self.major = major
    
    def get_details(self):
        return f"Student: {self.name}, ID: {self.id}, Major: {self.major}"

class Staff(Person):
    def __init__(self, name, id, position):
        super().__init__(name, id)
        self.position = position
    
    def get_details(self):
        return f"Staff: {self.name}, ID: {self.id}, Position: {self.position}"

# University system class
class UniversitySystem:
    def __init__(self):
        self.people = []
    
    @dispatch(Professor)
    def add_person(self, person):
        self.people.append(person)
    
    @dispatch(Student)
    def add_person(self, person):
        self.people.append(person)
    
    @dispatch(Staff)
    def add_person(self, person):
        self.people.append(person)
    
    def display_people(self):
        print("\nUniversity People:")
        print("-----------------")
        for person in self.people:
            print(person.get_details())

# Demonstration
if __name__ == "__main__":
    # Create university system
    university = UniversitySystem()
    
    # Create people
    prof1 = Professor("Dr. Smith", "P100", "Computer Science")
    prof2 = Professor("Dr. Johnson", "P101", "Mathematics")
    student1 = Student("Alice", "S200", "Biology")
    student2 = Student("Bob", "S201", "Physics")
    staff1 = Staff("Mr. Davis", "ST300", "Librarian")
    staff2 = Staff("Ms. Wilson", "ST301", "Accountant")
    
    # Add people to university
    university.add_person(prof1)
    university.add_person(prof2)
    university.add_person(student1)
    university.add_person(student2)
    university.add_person(staff1)
    university.add_person(staff2)
    
    # Display all people
    university.display_people()