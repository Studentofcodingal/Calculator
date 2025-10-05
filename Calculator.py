def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    return x / y

print("The Calculator")
while True:
    operations = int(input("Enter an operation:(1-addition, 2-subtraction, 3-multiplication, 4-division) : "))
    if operations == 1:
        num1 = int(input("Enter first number : "))
        num2 = int(input("Enter second number : "))
        print(num1, "+", num2, "=", add(num1, num2))

    elif operations == 2:
        num1 = int(input("Enter first number : "))
        num2 = int(input("Enter second number : "))
        print(num1, "-", num2, "=", subtract(num1, num2))

    elif operations == 3:
        num1 = int(input("Enter first number : "))
        num2 = int(input("Enter second number : "))
        print(num1, "x", num2, "=", multiply(num1, num2))

    elif operations == 4:
        num1 = int(input("Enter first number : "))
        num2 = int(input("Enter second number : "))
        print(num1, "/", num2, "=", divide(num1, num2))