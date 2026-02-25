"""
__main__.py
Entry point to run a demonstration of the Smart Library System.
"""

from .core import Book, Library


def main():
    """Demonstrate the Smart Library System features."""
    
    print("=" * 60)
    print("SMART LIBRARY SYSTEM DEMONSTRATION")
    print("=" * 60)
    
    # Part 1: Magic Methods Demo
    print("\n--- PART 1: Magic Methods ---")
    
    # Create books
    book1 = Book("1984", "George Orwell", 328)
    book2 = Book("Animal Farm", "George Orwell", 112)
    book3 = Book("1984", "George Orwell", 328)
    
    # __str__ demo
    print(f"\nBook 1: {book1}")
    print(f"Book 2: {book2}")
    
    # __len__ demo
    print(f"\nBook 1 has {len(book1)} pages")
    print(f"Book 2 has {len(book2)} pages")
    
    # __eq__ demo
    print(f"\nbook1 == book3? {book1 == book3}")
    print(f"book1 == book2? {book1 == book2}")
    
    # Create library with Admin role
    print("\n--- Creating Library with Admin Role ---")
    library = Library("Central Library", user_role="Admin")
    
    # Add books
    print("\n--- Adding Books (with decorators) ---")
    library.add_book(book1)
    library.add_book(book2)
    
    # __len__ and __getitem__ demo
    print(f"\nLibrary has {len(library)} books")
    print(f"First book: {library[0]}")
    
    # __iter__ demo
    print("\n--- Iterating through Library ---")
    for book in library:
        print(f"  - {book}")
    
    # Part 2: Decorators Demo
    print("\n--- PART 2: Decorators & Access Control ---")
    
    # Borrow and return items (with logging)
    print("\n--- Borrowing/Returning Items (with logging) ---")
    library.borrow_item(book1)
    library.return_item(book1)
    
    # Access control demo
    print("\n--- Access Control Demo ---")
    guest_library = Library("Guest Library", user_role="Guest")
    
    try:
        guest_library.add_book(book1)
    except PermissionError as e:
        print(f"❌ Error: {e}")
    
    # Part 3: Duck Typing Demo
    print("\n--- PART 3: Duck Typing Demo ---")
    
    class Magazine:
        """A simple Magazine class to demonstrate duck typing."""
        def __init__(self, title):
            self.title = title
    
    magazine = Magazine("National Geographic")
    print("\nBorrowing a Magazine (duck typing):")
    library.borrow_item(magazine)
    
    print("\n" + "=" * 60)
    print("DEMONSTRATION COMPLETE")
    print("=" * 60)


if __name__ == "__main__":
    main()