"""
Question:
Design a class Book with:
- Instance attributes: title, author, pages, and is_issued (default False).
- A class attribute library_name = "PG Central Library".
- A method issue() that sets is_issued = True and prints a confirmation, but prints a warning instead if the book is already issued.
- A method return_book() that sets is_issued = False.
Create two Book objects, issue one of them, and use vars() to print the full state of both objects.
"""

class Book:
    # Class attribute
    library_name = "PG Central Library"

    def __init__(self, title, author, pages, is_issued=False):
        self.title = title
        self.author = author
        self.pages = pages
        self.is_issued = is_issued

    def issue(self):
        if self.is_issued:
            print(f"Warning: The book '{self.title}' is already issued.")
        else:
            self.is_issued = True
            print(f"Confirmation: The book '{self.title}' has been successfully issued.")

    def return_book(self):
        if self.is_issued:
            self.is_issued = False
            print(f"The book '{self.title}' has been returned.")
        else:
            print(f"The book '{self.title}' was not issued in the first place.")

if __name__ == "__main__":
    # Create two Book objects
    book1 = Book("1984", "George Orwell", 328)
    book2 = Book("To Kill a Mockingbird", "Harper Lee", 281)

    print(f"Library Name: {Book.library_name}\n")

    # Issue one of them
    book1.issue()

    # Use vars() to print the full state of both objects
    print("\nState of book1:")
    print(vars(book1))
    
    print("\nState of book2:")
    print(vars(book2))
