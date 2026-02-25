"""
core.py
Contains the Book and Library classes for the Smart Library System.
"""

from .utils import track_access, permission_check


class Book:
    """Represents a book with title, author, and pages."""
    
    def __init__(self, title, author, pages):
        """
        Initialize a Book instance.
        
        Args:
            title (str): The title of the book
            author (str): The author of the book
            pages (int): Number of pages in the book
        """
        self.title = title
        self.author = author
        self.pages = pages
    
    def __str__(self):
        """
        Return a user-friendly string representation of the book.
        
        Returns:
            str: Formatted as "Title by Author"
        """
        return f'"{self.title}" by {self.author}'
    
    def __len__(self):
        """
        Return the number of pages in the book.
        
        Returns:
            int: Number of pages
        """
        return self.pages
    
    def __eq__(self, other):
        """
        Compare two books for equality based on title and author.
        
        Args:
            other (Book): Another book to compare with
        
        Returns:
            bool: True if both books have same title and author
        """
        if not isinstance(other, Book):
            return False
        return self.title == other.title and self.author == other.author


class Library:
    """Represents a library that can hold multiple books."""
    
    def __init__(self, name, user_role="Guest"):
        """
        Initialize a Library instance.
        
        Args:
            name (str): The name of the library
            user_role (str): The role of the user (default: "Guest")
        """
        self.name = name
        self.user_role = user_role
        self.books = []  # List to store Book objects
    
    @permission_check("Admin")
    @track_access
    def add_book(self, book):
        """
        Add a book to the library. Requires Admin role.
        
        Args:
            book (Book): The book to add
        """
        self.books.append(book)
        print(f'Added {book} to {self.name}')
    
    @track_access
    def borrow_item(self, item):
        """
        Borrow an item from the library (demonstrates duck typing).
        
        Args:
            item: Any object with a .title attribute
        """
        if hasattr(item, 'title'):
            print(f"Borrowing: {item.title}")
        else:
            print("Cannot borrow: item has no title")
    
    @track_access
    def return_item(self, item):
        """
        Return an item to the library.
        
        Args:
            item: Any object with a .title attribute
        """
        if hasattr(item, 'title'):
            print(f"Returning: {item.title}")
        else:
            print("Cannot return: item has no title")
    
    def __getitem__(self, index):
        """
        Allow indexing and iteration over the library's books.
        
        Args:
            index (int): The index of the book
        
        Returns:
            Book: The book at the specified index
        """
        return self.books[index]
    
    def __len__(self):
        """
        Return the number of books in the library.
        
        Returns:
            int: Number of books
        """
        return len(self.books)
    
    def __iter__(self):
        """
        Make the library iterable.
        
        Returns:
            iterator: Iterator over the books list
        """
        return iter(self.books)