import sys

def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b
num1 = float(input("enter first number:"))
operation = input("Sellect operation addition \n subtraction \n multiplication \n division \n")
num2 = float(input("enter second number:"))

if operation == "addition":
    print(f"{num1} + {num2} = {add(num1, num2)}")
elif operation == "subtraction":
    print(f"{num1} - {num2} = {subtract(num1, num2)}")
elif operation == "multiplication":
    print(f"{num1} * {num2} = {multiply(num1, num2)}")
elif operation == "division":
    print(f"{num1} / {num2} = {divide(num1, num2)}")

