def numInput():
    while True:
        try:
            numInput = float(input("Enter the number: "))
        except ValueError:
            print("You must enter number!")
        else:
            return numInput


operators = (
    {"operator": "+"},
    {"operator": "-"},
    {"operator": "*"},
    {"operator": "/"},
)


def operatorInput():
    while True:
        operatorInput = input("Choose a operator ('+', '-', '*', '/'): ")
        for mode in operators:
            if operatorInput == mode["operator"]:
                return operatorInput
        else:
            print("Invalid operator! Please try again!")


def add(num1, num2):
    print(f"The result is: {num1 + num2}")


def minus(num1, num2):
    print(f"The result is: {num1 - num2}")


def multiply(num1, num2):
    print(f"The result is: {num1 * num2}")


def divide(num1, num2):
    print(f"The result is: {num1 / num2}")


print("Welcome to calculator!")

num1 = numInput()
operator = operatorInput()
num2 = numInput()

if operator == "+":
    add(num1, num2)
elif operator == "-":
    minus(num1, num2)
elif operator == "*":
    multiply(num1, num2)
elif operator == "/":
    divide(num1, num2)
else:
    print("you are making mistake")
