"""
Smart Library System
A demonstration of advanced Python features: OOP, Magic Methods, Decorators, Closures.
"""

from .core import Book, Library
from .utils import track_access, permission_check

__all__ = ['Book', 'Library', 'track_access', 'permission_check']
__version__ = '1.0.0'