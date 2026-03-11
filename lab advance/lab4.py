from multipledispatch import dispatch

class DigitSum:
    def __init__(self):
        pass

    @dispatch(int)
    def sum_digits(self, num):
        num = abs(num)
        total = 0
        while num > 0:
            total += num % 10
            num = num // 10
        return total

    @dispatch(str)
    def sum_digits(self, num_str):
        total = 0
        for char in num_str:
            if char.isdigit():
                total += int(char)
        return total

    @dispatch(float)
    def sum_digits(self, num):
        num_str = str(abs(num)).replace('.', '')
        return self.sum_digits(num_str)


digit_sum = DigitSum()

print(digit_sum.sum_digits(234))       
print(digit_sum.sum_digits(-987))      
print(digit_sum.sum_digits("1234"))    
print(digit_sum.sum_digits(45.67))     
print(digit_sum.sum_digits(-89.12))
#end of exercise 1

class Account:
    def __init__(self, account_id, balance, annual_interest_rate):
        self.__account_id = account_id
        self.__balance = balance
        self.__annual_interest_rate = annual_interest_rate

    def get_account_id(self):
        return self.__account_id

    def get_balance(self):
        return self.__balance

    def get_annual_interest_rate(self):
        return self.__annual_interest_rate

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Insufficient balance or invalid amount.")

class SavingsAccount(Account):
    def __init__(self, account_id, balance, annual_interest_rate, minimum_balance):
        super().__init__(account_id, balance, annual_interest_rate)
        self.__minimum_balance = minimum_balance

    def withdraw(self, amount):
        if self.get_balance() - amount >= self.__minimum_balance:
            super().withdraw(amount)
        else:
            print("Withdrawal would drop balance below minimum balance.")

class CheckingAccount(Account):
    def __init__(self, account_id, balance, annual_interest_rate, overdraft_limit):
        super().__init__(account_id, balance, annual_interest_rate)
        self.__overdraft_limit = overdraft_limit

    @dispatch(float)
    def withdraw(self, amount):
        if amount > 0 and self.get_balance() - amount >= -self.__overdraft_limit:
            self._Account__balance -= amount
        else:
            print("Overdraft limit exceeded or invalid amount.")

    @dispatch(float, float)
    def withdraw(self, amount, fee):
        total_amount = amount + fee
        if total_amount > 0 and self.get_balance() - total_amount >= -self.__overdraft_limit:
            self._Account__balance -= total_amount
        else:
            print("Overdraft limit exceeded or invalid amount.")

# Initialize an Account with ID 1122, a balance of $20,000, and an interest rate of 4.5%
account = Account(1122, 20000, 4.5)

# Perform a withdrawal of $2,500
account.withdraw(2500)

# Deposit $3,000
account.deposit(3000)

# Print the final balance
print(f"Final balance: ${account.get_balance()}")

# Demonstrate method overloading in CheckingAccount
checking_account = CheckingAccount(1122, 20000, 4.5, 5000)

# Make a withdrawal with a fee
checking_account.withdraw(2500.0, 50.0)

# Print the final balance
print(f"Final balance in checking account: ${checking_account.get_balance()}")




class Book:
    def __init__(self, title="", author=""):
        self.title = title
        self.author = author
    
    def display(self):
        print(f"Book: {self.title} by {self.author}")


class Fiction(Book):
    def __init__(self, title="", author="", reading_level=0):
        super().__init__(title, author)
        self.reading_level = reading_level
    
    def display(self):
        print(f"Fiction - {self.title} by {self.author} (Level {self.reading_level})")


class NonFiction(Book):
    def __init__(self, title="", author="", num_pages=0):
        super().__init__(title, author)
        self.num_pages = num_pages
    
    def display(self):
        print(f"Non-Fiction - {self.title} by {self.author} ({self.num_pages} pages)")


library = [
    Fiction("To Kill a Mockingbird", "Harper Lee", 6),
    NonFiction("Atomic Habits", "James Clear", 320),
    Fiction("The Great Gatsby", "F. Scott Fitzgerald", 7),
    NonFiction("Educated", "Tara Westover", 352)
]

print("=== LIBRARY CATALOG ===")
for book in library:
    book.display()