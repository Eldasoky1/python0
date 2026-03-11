'''
Design and implement a Hospital Management System using object-oriented
programming (OOP) principles in Python. The system should define an abstract class
“Person” with attributes “name” and “ID”, along with a get_details() method to return the details of the inherited classes.
There are two derived classes:
 “Doctor” with an additional attribute “specialization” (e.g., Cardiologist,
Neurologist).
 “Patient” with an additional attribute “ailment” (e.g., Fever, Diabetes).
 “Nurse” with an additional attribute “shift” (e.g., Morning, Night).
A “HospitalSystem” class should manage a list variable called “people” to store
doctors, patients, and nurses. The class should implement multiple versions of the
add_person() method:
One version of add_person() should accept a Doctor object and add it to the people
list. Another version should accept a Patient object and add it to the people list.
Another version should accept a Nurse object and add it to the people list.
The HospitalSystem class should also have a display_people() method to return the
details of each person in the system. Use the multipledispatch library for method
overloading. Create instances of HospitalSystem, Doctor, Patient, and Nurse. Add
them to the hospital system and display their information.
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
class doctor(person):
    def __init__(self, name, ID, specialization):
        super().__init__(name, ID)
        self.specialization = specialization
    def get_details(self):
        return f'Doctor Name: {self.name}, ID: {self.ID}, Specialization: {self.specialization}'
class patient(person):
    def __init__(self, name, ID, ailment):
        super().__init__(name, ID)
        self.ailment=ailment
    def get_details(self):
        return f'Patient Name: {self.name}, ID: {self.ID}, Ailment: {self.ailment}'
class nurse(person):
     def __init__(self, name, ID, shift):
        super().__init__(name, ID)
        self.shift=shift
     def get_details(self):
        return f'Nurse Name: {self.name}, ID: {self.ID}, Ailment: {self.shift}'
        
class HospitalSystem:
    def __init__(self):
        self.people = []
    @dispatch(doctor)
    def add_person(self, person):
        self.people.append(person)
    @dispatch(patient)
    def add_person(self, person):
        self.people.append(person)
    @dispatch(nurse)
    def add_person(self, person):
        self.people.append(person)
        
    def display_people(self):
        for person in self.people:
            print( person.get_details())
            
# Create instances of HospitalSystem, Doctor, Patient, and Nurse
hospital= HospitalSystem()
doctor1 = doctor("Dr. Smith", 101, "Cardiologist")
patient1 = patient("John Doe", 201, "Fever")
nurse1 = nurse("Jane Doe", 301, "Morning")
doctor2 = doctor("Dr. Brown", 102, "Neurologist")
patient2 = patient("Alice", 202, "Diabetes")
nurse2 = nurse("Bob", 302, "Night")
hospital.add_person(doctor1)
hospital.add_person(patient1)
hospital.add_person(nurse1)
hospital.add_person(doctor2)
hospital.add_person(patient2)
hospital.add_person(nurse2)
hospital.display_people()
        