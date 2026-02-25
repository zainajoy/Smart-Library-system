# Smart Library System

A Python bootcamp project demonstrating advanced Python features including OOP, magic methods, decorators, closures, and proper package structure.

## Features

- **Object-Oriented Programming**: `Book` and `Library` classes
- **Magic Methods**: `__str__`, `__len__`, `__eq__`, `__getitem__`, `__iter__`
- **Decorators**: Logging decorator and access control decorator
- **Closures**: Permission-checking closure for role-based access
- **Duck Typing**: Methods work with any object that has a `.title` attribute

## Installation
```bash
git clone <your-repo-url>
cd library_system
```

## Usage

Run the demonstration:
```bash
python -m library_system
```

## Project Structure
```
library_system/
├── __init__.py       # Package initialization
├── core.py           # Book and Library classes
├── utils.py          # Decorators and closures
└── __main__.py       # Demo script
```

## Method Resolution Order (MRO) Analysis

If we create a `DigitalBook` class that inherits from both `Book` and a hypothetical `Software` class:
```python
class Software:
    def install(self):
        pass

class DigitalBook(Book, Software):
    pass
```

The MRO would be:
```
DigitalBook -> Book -> Software -> object
```

Python uses the **C3 Linearization algorithm** to determine MRO. This ensures:
1. Child classes are checked before parents
2. Parent order matches the inheritance declaration
3. A class appears only once in the MRO

You can check the actual MRO with:
```python
print(DigitalBook.__mro__)
```

## Duck Typing Example

The `borrow_item()` method demonstrates duck typing:
```python
library.borrow_item(book)  # Works with Book
library.borrow_item(magazine)  # Works with any object that has .title
```

## Requirements

- Python 3.12+

## Author

[joy zaina]

## License

MIT License
