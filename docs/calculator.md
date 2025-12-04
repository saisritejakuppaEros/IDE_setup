# Calculator Module

## Overview
The calculator module provides basic mathematical operations that can be used to perform calculations on numbers.

## Purpose
This module is used to perform common mathematical operations including addition, subtraction, multiplication, division, and logarithmic calculations.

## Functions

### Addition
**Function:** `addition(a, b)`

**Input:**
- `a` - First number
- `b` - Second number

**Output:**
- Returns the sum of `a` and `b` (a number)

**Use Case:**
Adds two numbers together.

---

### Subtraction
**Function:** `subtraction(a, b)`

**Input:**
- `a` - First number (minuend)
- `b` - Second number (subtrahend)

**Output:**
- Returns the result of subtracting `b` from `a` (a number)

**Use Case:**
Subtracts the second number from the first number.

---

### Multiplication
**Function:** `multiplication(a, b)`

**Input:**
- `a` - First number
- `b` - Second number

**Output:**
- Returns the product of `a` and `b` (a number)

**Use Case:**
Multiplies two numbers together.

---

### Division
**Function:** `division(a, b)`

**Input:**
- `a` - First number (dividend)
- `b` - Second number (divisor)

**Output:**
- Returns the result of dividing `a` by `b` (a number)
- Raises an error if `b` is zero

**Use Case:**
Divides the first number by the second number. Cannot divide by zero.

---

### Logarithm
**Function:** `logarithm(a)`

**Input:**
- `a` - A positive number

**Output:**
- Returns the natural logarithm (base e) of `a` (a number)
- Raises an error if `a` is zero or negative

**Use Case:**
Calculates the natural logarithm of a positive number.

---

## Example Usage

```python
from calculator import addition, subtraction, multiplication, division, logarithm

# Add two numbers
result = addition(10, 5)  # Returns 15

# Subtract two numbers
result = subtraction(10, 5)  # Returns 5

# Multiply two numbers
result = multiplication(10, 5)  # Returns 50

# Divide two numbers
result = division(10, 5)  # Returns 2.0

# Calculate logarithm
result = logarithm(10)  # Returns approximately 2.302
```

