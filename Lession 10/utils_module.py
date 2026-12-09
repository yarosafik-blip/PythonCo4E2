def is_even(n):
    """Check if number is even."""
    return n % 2 == 0

def greet(name):
    """Return a greeting message."""
    return f"Hello, {name}!"

def clamp(val, min_val, max_val):
    """Clamp a value within min and max boundaries."""
    return max(min_val, min(val, max_val))
