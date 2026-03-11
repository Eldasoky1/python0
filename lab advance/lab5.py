from abc import ABC, abstractmethod
from multipledispatch import dispatch
class Account(ABC):
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.balance = balance

    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass
class SavingAccount(Account):
    def __init__(self, account_number, balance, interest_rate):
        super().__init__(account_number, balance)
        self.interest_rate = interest_rate

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"You have deposited {amount} successfully. New balance is {self.balance}.")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount > 0 and self.balance >= amount:
            self.balance -= amount
            print(f"You have withdrawn {amount} successfully. New balance is {self.balance}.")
        else:
            print("Insufficient balance or invalid amount.")
class CheckingAccount(Account):
    def __init__(self, account_number, balance, overdraft_limit):
        super().__init__(account_number, balance)
        self.overdraft_limit = overdraft_limit

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"You have deposited {amount} successfully. New balance is {self.balance}.")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount > 0 and self.balance - amount >= -self.overdraft_limit:
            self.balance -= amount
            print(f"You have withdrawn {amount} successfully. New balance is {self.balance}.")
        else:
            print("Overdraft limit exceeded or invalid amount.")
# Example usage
savings_account = SavingAccount("SA123", 1000, 0.05)
savings_account.deposit(500)
savings_account.withdraw(200)
savings_account.withdraw(1500)  # Should print an error message

checking_account = CheckingAccount("CA123", 1000, 500)
checking_account.deposit(500)
checking_account.withdraw(200)
checking_account.withdraw(1500)  # Should allow this due to overdraft limit
checking_account.withdraw(2000)  # Should print an error message
#end of question 1





class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age
    def get_age(self):
        return self.__age
    def set_age(self, age):
        if age > 0:
            self.__age = age
        else:
            print("Age must be positive.")
    def display_info(self):
        print(f"Name: {self.name}, Age: {self.__age}")
class Employee(Person):
    def __init__(self, name, age, salary):
        super().__init__(name, age)
        self.salary = salary
    # Overriding the display_info method including salary
    
    def display_info(self):
        print(f"Name: {self.name}, Age: {self.get_age()}, Salary: {self.salary}")
        
Person1 = Person("John", 30)
Person1.display_info()
Person1.set_age(25)




class Animal(ABC):
    def __init__(self, name):
        self.name = name
    @abstractmethod
    def sound(self):
        pass
    def display_name(self):
        pass
class Dog(Animal):
    def __init__(self, name,breed):
        super().__init__(name)
        self.breed = breed
    def sound(self):
        return "Bark"
    def play(self,minutes,toy):
        if minutes > 0:
            print(f"{self.name} is playing with {toy} for {minutes} minutes.")
        else:
            print("Play time must be positive.") 
    @dispatch( )
    def play(self,minutes):
        if minutes > 0:
            print(f"{self.name} is playing for {minutes} minutes.")
        else:
            print("Play time must be positive.")
            
            
            
            
            
            
            
    
            
class cat(Animal):
    def __init__(self, name, color):
        super().__init__(name)
        self.color = color
    def sound(self):
        return "Meow"
    def sleep(self,hours):
        if hours > 0:
            print(f"{self.name} is sleeping for {hours} hours.")
        else:
            print("Sleep time must be positive.")
dog1= Dog("Buddy", "Golden Retriever")
cat1 = cat("Kitty", "White")
dog1.play(30, "ball")
cat1.sleep(5)
dog1.display_name()
cat1.display_name()
        
    
    

        
    
        