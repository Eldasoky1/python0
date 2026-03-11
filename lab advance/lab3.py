class person:
    def __init__(self, name, age, adress, phone, email):
        self.__name = name
        self.__age = age
        self.__adress = adress
        self.__phone = phone
        self.__email = email
        print(f'person {self.__name} ')
        
    def get_info(self):
        print(f'name:{self.__name},\n adress:{self.__adress},\nphone:{self.__phone},\nemail:{self.__email}')
    
    def get_name(self):
        return self.__name

class student(person):
    def __init__(self, name, age, adress, phone, email, grade):
        super().__init__(name, age, adress, phone, email)
        self.__grade = grade
    
    def display(self):
        self.get_info()
        print(f'grade:{self.__grade}')        

class date:
    def __init__(self, day, month, year):
        self.__day = day
        self.__month = month
        self.__year = year
        print('data created')
    def display_time(self):
        print(f'{self.__day:02d}/{self.__month:02d}/{self.__year:02d}')
        
class employee(person):
    def __init__(self, name, age, adress, phone, email, job, salary, location, hire_date):
        super().__init__(name, age, adress, phone, email)
        self.__job = job
        self.__salary = salary
        self.__location = location
        self.__hire_date = hire_date
    def display(self):
        self.get_info()
        self.__hire_date.display_time()
        print(f'job:{self.__job},\n salary:{self.__salary},\nlocation:{self.__location}')

class faculity(employee):
    def __init__(self, name, age, adress, phone, email, job, salary, location, hire_date, rank):
        super().__init__(name, age, adress, phone, email, job, salary, location, hire_date)
        self.__rank = rank
    def display(self):
        super().display()
        print(f'rank:{self.__rank}')

a = person('ahmed', 30, 'cairo', 123456, 'email')
a.get_info()
d = date(1, 1, 2021)
c = employee('ahmed', 30, 'cairo', 123456, 'email', 'eng', 10000, 'cairo', d)
d.display_time()
c.display()

# end of lab3.py
class Animal:
    def __init__(self, name):
        self.name = name
        self.age = 0

    def eat(self):
        print(f"{self.name} is eating.")

    def sleep(self):
        print(f"{self.name} is sleeping.")


class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def bark(self):
        print(f"{self.name} is barking.")


dog = Dog("Buddy", "Labrador")

print(f"Name: {dog.name}")
print(f"Breed: {dog.breed}")
print(f"Age: {dog.age}")

dog.eat()
dog.sleep()
dog.bark()