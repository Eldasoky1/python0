"""
Write a python program which act as a simple interacƟve calculator
designed to perform basic arithmeƟc operaƟons—addiƟon, subtracƟon,
mulƟplicaƟon, and division—while demonstraƟng robust excepƟon
handling. The program prompts the user to input two numbers and
choose an operaƟon. It then performs the selected operaƟon and
displays the result. The program is designed to handle common
excepƟons that may arise during the calculaƟon process
(ZeroDivisionError – TypeError – ValueError – OverflowError). The
program conƟnuously asks the user if they want to perform another
calculaƟon, allowing mulƟple operaƟons in one session. It is designed to
be user-friendly, with clear prompts and error messages, ensuring a
smooth user experience even when mistakes are made.;
"""
def platform_calc(a,b,operation):
    try:
        if operation == 'add'or operation == '+':
            result= a + b
        elif operation == 'subtract' or operation == '-':
            result= a - b
        elif operation == 'multiply' or operation == '*':
            result= a * b
        elif operation == 'divide' or operation == '/':
            result= a / b
        else:
            raise ValueError("Invalid operation. Please choose from +, -, *, /.")
        print (f"Result:{result} ")
    except ZeroDivisionError as e:
        print(e)
    except TypeError as s:
        print(s)
    except ValueError as a:
        print(a)
    except OverflowError as d:
        print(d)
        
def get_number(promot):
    while True:
        try:
            return float(input(promot))
        except ValueError:
            print("Invalid input. Please enter a number.")
            
print("welcome to the calculator")
calc=True

while calc==True:
    a=get_number("enter the frist number")
    b=get_number("enter the second number")
    operation=input("choose an operation (+,-,*,/):")
    platform_calc(a,b,operation)
    cont=input("do you want to perform another calculaƟon? (yes/no):")
    calc=cont.lower() == 'yes'
print("thank you for using the calculator")

#question2
class account:
    def _init_(self,salary):
        self.__salary=salary
    def getsalary(self):
        return self.__salary
    def setsalary(self,news):
        self.__salary=news
    def calcProfit(self,amount):
        try:
            
            return (amount/self.__salary)*100
        except TypeError:
            print("must be a number1")
        except ZeroDivisionError:
            print("Cannot divide by zero1")   
        except OverflowError:
            print("the number is too large1")
        except ValueError:
            print("Invalid value1")    
        except Exception as e:
            print("Something went wrong1",e) 
try:
    Salary=float(input("enter initial salary: "))
    Profit=float(input("Enter total returns: "))
    obj = account(Salary)
    print(f"Profit percentage is {obj.calcProfit(Profit)}")
except TypeError as t:
            print(t)
except ValueError as d:
            print(d)
except ZeroDivisionError as r:
            print(r)   
except OverflowError as c:
            print(c)
except Exception as e:
            print(e)
