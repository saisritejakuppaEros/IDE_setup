import random


def random_number_generator(min_value=0, max_value=100):
    """
    Generate a random integer between min_value and max_value (inclusive).
    
    Args:
        min_value (int): The minimum value (default: 0)
        max_value (int): The maximum value (default: 100)
    
    Returns:
        int: A random integer between min_value and max_value
    
    Example:
        >>> random_number_generator()
        42
        >>> random_number_generator(1, 10)
        7
    """
    return random.randint(min_value, max_value)


def random_float_generator(min_value=0.0, max_value=1.0):
    """
    Generate a random float between min_value and max_value.
    
    Args:
        min_value (float): The minimum value (default: 0.0)
        max_value (float): The maximum value (default: 1.0)
    
    Returns:
        float: A random float between min_value and max_value
    
    Example:
        >>> random_float_generator()
        0.742341
        >>> random_float_generator(1.5, 9.5)
        6.234567
    """
    return random.uniform(min_value, max_value)

