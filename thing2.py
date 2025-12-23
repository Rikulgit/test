import sys
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return None
    return a / b

def main():
    print("simple calculator")
    num1 = float(input("first number: "))
    operation = input("operation (+, -, *, /): ")
    num2 = float(input("second number: "))
    if operation == '+':
        result = add(num1, num2)
    elif operation == '-':
        result = subtract(num1, num2)
    elif operation == '*':
        result = multiply(num1, num2)
    elif operation == '/':
        result = divide(num1, num2)
        if result is None:
            print("Error: Division by zero is not allowed.")
            return
    else:
        print("Error: Invalid operation.")
        return
    print("Result:", result)

if __name__ == "__main__":
    main()