"""
utils.py
Contains decorators and utility functions for the Smart Library System.
"""

import functools
from datetime import datetime


def track_access(func):
    """
    Decorator that logs method calls with timestamp.
    
    Args:
        func: The function to be decorated
    
    Returns:
        function: Wrapped function with logging
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # Get current timestamp
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Get function name
        func_name = func.__name__
        
        # Log the call
        print(f"[{timestamp}] Called {func_name} with args={args[1:]}, kwargs={kwargs}")
        
        # Execute the original function
        result = func(*args, **kwargs)
        
        return result
    
    return wrapper
def permission_check(required_role):
    """
    Closure that creates a decorator for role-based access control.
    
    Args:
        required_role (str): The role required to execute the function
    
    Returns:
        function: A decorator that checks permissions
    """
    def decorator(func):
        """
        The actual decorator that wraps the function.
        
        Args:
            func: The function to be decorated
        
        Returns:
            function: Wrapped function with permission check
        """
        @functools.wraps(func)
        def wrapper(self, *args, **kwargs):
            # Check if the user has the required role
            user_role = getattr(self, 'user_role', None)
            
            if user_role != required_role:
                raise PermissionError(
                    f"Access denied. Required role: {required_role}, "
                    f"but user has role: {user_role}"
                )
            
            # If permission granted, execute the function
            return func(self, *args, **kwargs)
        
        return wrapper
    
    return decorator