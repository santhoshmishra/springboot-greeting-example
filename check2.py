def borrow_book(book_title, borrowed_books, library_name):  # Function to borrow a book
    borrowed_books.append(book_title)
    print(f"{book_title} borrowed from {library_name}.")

def return_book(book_title, borrowed_books, library_name):  # Function to return a book
    if book_title in borrowed_books:
        borrowed_books.remove(book_title)
        print(f"{book_title} returned to {library_name}.")
    else:
        print(f"{book_title} was not borrowed from {library_name}.")

def show_borrowed_books(borrowed_books, library_name):  # Function to display borrowed books
    if borrowed_books:
        print(f"Borrowed books in {library_name}: {borrowed_books}")
    else:
        print(f"No books borrowed in {library_name}.")

# Function to process library actions
def process_library_actions(library_name, book1, book2, borrowed_books):
    borrow_book(book1, borrowed_books, library_name)
    borrow_book(book2, borrowed_books, library_name)
    show_borrowed_books(borrowed_books, library_name)
    return_book(book1, borrowed_books, library_name)
    show_borrowed_books(borrowed_books, library_name)

# Test the code
if __name__ == "__main__":
    # Create two separate lists for borrowed books
    city_library_books = []
    school_library_books = []
    
    print("--- Testing City Library ---")
    process_library_actions("City Library", "Harry Potter", "The Hobbit", city_library_books)
    
    print("\n--- Testing School Library ---")
    process_library_actions("School Library", "Python 101", "Math Basics", school_library_books)
    
    # Show final states
    print("\n--- Final States ---")
    show_borrowed_books(city_library_books, "City Library")
    show_borrowed_books(school_library_books, "School Library")



