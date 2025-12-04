# Generator Module

## Module Name
generator

## Purpose / What it is used for
The generator module provides functions to generate random numbers. It can create random integers and random floating-point numbers within specified ranges. This is useful when you need random values for testing, simulations, or any application that requires randomness.

## Inputs
- **random_number_generator**: 
  - `min_value` (optional): Minimum integer value (default: 0)
  - `max_value` (optional): Maximum integer value (default: 100)

- **random_float_generator**:
  - `min_value` (optional): Minimum float value (default: 0.0)
  - `max_value` (optional): Maximum float value (default: 1.0)

## Outputs
- **random_number_generator**: Returns a random integer between min_value and max_value (inclusive)
- **random_float_generator**: Returns a random floating-point number between min_value and max_value

## Basic structure
The module contains two main functions:
- `random_number_generator()` - Generates random integers
- `random_float_generator()` - Generates random floating-point numbers

Both functions accept optional minimum and maximum value parameters to define the range of random numbers to generate.

