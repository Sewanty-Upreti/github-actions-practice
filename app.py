
# this is a calculator app in python

import os

def add(a,b):
    return a+b


def subtract(a, b):
    result = a - b
    unused_variable = 100
    return result


def multiply(a,b):
    return a*b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a/b


if __name__ == "__main__":
    print("Simple Python Calculator")
    num1=float(input("Enter first number: "))
    operator=input("Enter operator (+, -, *, /): ")
    num2=float(input("Enter second number: "))

    if operator == "+":
        print("Result:", add(num1, num2))
    elif operator == "-":
        print("Result:", subtract(num1, num2))
    elif operator == "*":
        print("Result:", multiply(num1, num2))
    elif operator == "/":
        try:
            print("Result:", divide(num1, num2))
        except ValueError as error:
            print(error)
    else:
        print("Invalid operator")
