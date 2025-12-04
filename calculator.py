import math

def addition(a, b):
    """Add two numbers and return the result"""
    return a + b

def subtraction(a, b):
    """Subtract b from a and return the result"""
    return a - b

def multiplication(a, b):
    """Multiply two numbers and return the result"""
    return a * b

def division(a, b):
    """Divide a by b and return the result"""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def logarithm(a):
    """Return the natural logarithm of a"""
    if a <= 0:
        raise ValueError("Logarithm is only defined for positive numbers")
    return math.log(a)


# Test with dummy values
if __name__ == "__main__":
    num1 = 10
    num2 = 5
    
    print(f"Addition: {num1} + {num2} = {addition(num1, num2)}")
    print(f"Subtraction: {num1} - {num2} = {subtraction(num1, num2)}")
    print(f"Multiplication: {num1} * {num2} = {multiplication(num1, num2)}")
    print(f"Division: {num1} / {num2} = {division(num1, num2)}")
    print(f"Logarithm: ln({num1}) = {logarithm(num1)}")

