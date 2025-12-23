# Simple Calculator Program
# This program demonstrates basic arithmetic operations in Python.
# It takes two numbers and an operation from the user and performs the calculation.

# We import the sys module to handle potential errors gracefully.
# sys is a standard Python module that provides access to system-specific parameters and functions.
import sys

# Define a function to add two numbers.
# Functions allow us to organize code into reusable blocks.
# This function takes two parameters (a and b) and returns their sum.
def add(a,    b):
    # The + operator performs addition in Python.
    return a + b

# Define a function to subtract two numbers.
# Similar to add, but uses the - operator for subtraction.
def subtract(a, b):
    return a - b

# Define a function to multiply two numbers.
# Uses the * operator for multiplication.
def multiply(a, b):
    return a * b

# Define a function to divide two numbers.
# Division uses the / operator, but we need to handle division by zero.
def divide(a, b):
    # Check if b is zero to avoid division by zero error.
    # In Python, dividing by zero raises a ZeroDivisionError.
    if b == 0:
        # Return None to indicate an error occurred.
        return None
    return a / b

# The main function is the entry point of the program.
# It contains the logic to get user input and perform calculations.
def main():
    # Print a welcome message to the user.
    # print() is a built-in function that outputs text to the console.
    print("Welcome to the Simple Calculator!")
    
    # Try-except block to handle potential errors during input or calculation.
    # This prevents the program from crashing if invalid input is provided.
    try:
        # Get the first number from the user.
        # input() is a built-in function that reads a line from the console.
        # float() converts the string input to a floating-point number.
        # We use float instead of int to allow decimal numbers.
        num1 = float(input("Enter the first number: "))
        
        # Get the operation from the user.
        # This will be a string like '+', '-', '*', or '/'.
        operation = input("Enter the operation (+, -, *, /): ")
        
        # Get the second number from the user.
        num2 = float(input("Enter the second number: "))
        
        # Use an if-elif-else statement to determine which operation to perform.
        # This is a conditional structure that executes different code based on conditions.
        if operation == '+':
            # Call the add function and store the result.
            result = add(num1, num2)
            # Print the result using string formatting.
            # f-strings (formatted string literals) allow embedding expressions inside strings.
            print(f"The result of {num1} + {num2} is {result}")
        elif operation == '-':
            result = subtract(num1, num2)
            print(f"The result of {num1} - {num2} is {result}")
        elif operation == '*':
            result = multiply(num1, num2)
            print(f"The result of {num1} * {num2} is {result}")
        elif operation == '/':
            result = divide(num1, num2)
            # Check if division was successful (not None).
            if result is not None:
                print(f"The result of {num1} / {num2} is {result}")
            else:
                # Handle division by zero.
                print("Error: Division by zero is not allowed.")
        else:
            # Handle invalid operation.
            print("Error: Invalid operation. Please use +, -, *, or /.")
    
    # Catch ValueError if the input cannot be converted to float.
    except ValueError:
        print("Error: Please enter valid numbers.")
    # Catch any other unexpected errors.
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# This is a special Python idiom.
# __name__ is a built-in variable that holds the name of the current module.
# When the script is run directly (not imported), __name__ is set to '__main__'.
# This ensures the main() function is only called when the script is executed directly.
if __name__ == "__main__":
    main()