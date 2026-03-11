from multipledispatch import dispatch
from abc import ABC, abstractmethod

class LibraryItem(ABC):
    def __init__(self, item_id, title, author):
        if not isinstance(item_id, str) or not item_id:
            raise TypeError("item_id must be a non-empty string.")
        if not isinstance(title, str) or not title:
            raise TabError("title must be a non-empty string.")
        if not isinstance(author, str) or not author:
            raise TabError("author must be a non-empty string.")
        self._item_id = item_id  # Changed to single underscore
        self._title = title      # Changed to single underscore
        self._author = author    # Changed to single underscore

    # Getters
    def getter(self):
        return f'item_id:{self._item_id}, title:{self._title}, author:{self._author}'
    
    def setter(self):
        return f'item_id:{self._item_id}, title:{self._title}, author:{self._author}'
    
    @dispatch(str)
    def borrow(self, borrower_name):
        if not borrower_name.strip():
            raise ValueError("Borrower name must be a non-empty string.")
        print(f"{borrower_name} borrowed '{self._title}'.")

    @dispatch(str, str)
    def borrow(self, borrower_name, borrow_date):
        if not borrower_name.strip():
            raise ValueError("Borrower name must be a non-empty string.")
        if not borrow_date.strip():
            raise ValueError("Borrow date must be a non-empty string.")
        print(f"{borrower_name} borrowed '{self._title}' on {borrow_date}.")
    
    # Abstract method
    @abstractmethod
    def display_info(self):
        pass
    
class Book(LibraryItem):
    def display_info(self):
        print(f'Book - Title: {self._title}, Author: {self._author}, Item ID: {self._item_id}')
    
class Magazine(LibraryItem):
    def __init__(self, item_id, title, author, issue_number):
        super().__init__(item_id, title, author)
        self._issue_number = issue_number

    def get_issue_number(self):
        return self._issue_number

    def set_issue_number(self, issue_number):
        self._issue_number = issue_number

    def display_info(self):
        print(f'Magazine - Title: {self._title}, Author: {self._author}, '
              f'Issue Number: {self._issue_number}, Item ID: {self._item_id}')
    

book = Book("B001", "The Great Gatsby", "F. Scott Fitzgerald")
magazine = Magazine("M001", "National Geographic", "Various Authors", 2025)

book.display_info()
magazine.display_info()

book.borrow("Alice")
magazine.borrow("Bob", "2025-04-23")

try:
    invalid_book = Book("", "", "")
except ValueError as e:
    print(f"Error during initialization: {e}")

try:
    book.borrow("")
except ValueError as e:
    print(f"Error during borrowing: {e}")