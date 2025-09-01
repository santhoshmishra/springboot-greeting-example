class Library:
    def __init__(self, library_name):  # Initialize the library with a name and empty book list
        self.library_name = library_name
        self.borrowed_books = []  # Each library has its own list of borrowed books
    
    def borrow_book(self, book_title):  # Method to borrow a book
        self.borrowed_books.append(book_title)
        print(f"{book_title} borrowed from {self.library_name}.")
    
    def return_book(self, book_title):  # Method to return a book
        if book_title in self.borrowed_books:
            self.borrowed_books.remove(book_title)
            print(f"{book_title} returned to {self.library_name}.")
        else:
            print(f"{book_title} was not borrowed from {self.library_name}.")
    
    def show_borrowed_books(self):  # Method to display borrowed books
        if self.borrowed_books:
            print(f"Borrowed books in {self.library_name}: {self.borrowed_books}")
        else:
            print(f"No books borrowed in {self.library_name}.")

# Function to process library actions
def process_library_actions(library, book1, book2):
    library.borrow_book(book1)
    library.borrow_book(book2)
    library.show_borrowed_books()
    library.return_book(book1)
    library.show_borrowed_books()

# Test the code
if __name__ == "__main__":
    # Create two separate libraries
    city_library = Library("City Library")
    school_library = Library("School Library")
    
    print("--- Testing City Library ---")
    process_library_actions(city_library, "Harry Potter", "The Hobbit")
    
    print("\n--- Testing School Library ---")
    process_library_actions(school_library, "Python 101", "Math Basics")
    
    # Show that libraries maintain separate states
    print("\n--- Final States ---")
    city_library.show_borrowed_books()
    school_library.show_borrowed_books()