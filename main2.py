def numInput():
    while True:
        try:
            numUser = float(input("Enter the number: "))
        except ValueError:
            print("You must enter number!")
        else:
            return numUser


operators = ("+", "-", "*", "/")


def operatorInput():
    while True:
        operatorUser = input("Choose a operator ('+', '-', '*', '/'): ")
        if operatorUser in operators:
            return operatorUser
        else:
            print("Invalid operator! Please try again!")


def add(num1, num2):
    addSum = num1 + num2
    print(f"The sum is: {addSum}")
    return addSum


def minus(num1, num2):
    different = num1 - num2
    print(f"The different is: {different}")
    return different


def multiply(num1, num2):
    product = num1 * num2
    print(f"The product is: {product}")
    return product


def divide(num1, num2):
    quotient = num1 / num2
    print(f"The quotient is: {quotient}")
    return quotient


print("Welcome to calculator!")

num1 = numInput()
operator = operatorInput()
num2 = numInput()

while True:
    if operator == "+":
        num1 = add(num1, num2)
        operator = operatorInput()
        num2 = numInput()
    elif operator == "-":
        num1 = minus(num1, num2)
        operator = operatorInput()
        num2 = numInput()
    elif operator == "*":
        num1 = multiply(num1, num2)
        operator = operatorInput()
        num2 = numInput()
    elif operator == "/":
        num1 = divide(num1, num2)
        operator = operatorInput()
        num2 = numInput()
    else:
        print("you are making mistake")
        break
