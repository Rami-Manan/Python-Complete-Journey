"""
Program 060: Simple Decorator
Description : Wraps a function to log its execution without changing
              the original function's code.
Explanation : A decorator is a function that takes another function and
              returns a new function that adds extra behavior around it.
              The '@decorator' syntax is shorthand for
              'func = decorator(func)'.
"""

def log_execution(func):
    """Decorator that prints a message before and after calling func."""
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}...")
        result = func(*args, **kwargs)
        print(f"{func.__name__} finished.")
        return result
    return wrapper

@log_execution
def greet(name):
    print(f"Hello, {name}!")

greet("Manan")
