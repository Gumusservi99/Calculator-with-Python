# This file have two version calculators. The first one is very simple and the second one is more better; It give you the list of your calculate history :

# 1. First version:

def cal(x, op, y):

    if op=="+": return x+y

    elif op=="-": return x-y

    elif op=="*": return x*y

    elif op=="/":
        if y==0: return "error, zero division"
        else: return x/y

    elif op=="//":
        if y==0: return "error, zero division"
        else: return x//y

    elif op=="%":
        if y==0: return "error, zero division"
        else: return x%y

    else: return " error, invalid item"

while True:

    x=input("first number: ")
    if x=="q":
        break

    op=input("op: ")

    y=input("sec number: ")

    print(cal(float(x), op, float(y)))



# 2. Better version with history list:

def calcualate (number1, op, number2):

    if op == "+":
        return number1 + number2

    elif op == "-":
        return number1 - number2

    elif op == "*":
        return number1 * number2

    elif op == "%":
        if number2 == 0 :
            print ("zero division error")
            return None
        else:
            return number1 % number2

    elif op == "/":
        if number2 == 0 :
            print ("zero division error")
            return None
        else:
            return number1 / number2

    elif op == "//":
        if number2 == 0 :
            print ("zero division error")
            return None
        else:
            return number1 // number2

    else:
        print("at least one of your input is not corect.")


history = []

while True:

    number1 = input("enter your first number (q for quit): ")

    if number1 == "q":
        print("\n-----your history list-----\n")

        for item in history:
            print(item)

        print("\nGoodbye!")
        break

    op = input ("enter your operator: ")

    number2 = float(input("enter your second number: "))

    result = calcualate(float(number1), op, number2)
    if result is not None:
        print(result)
        calculation = f"{number1} {op} {number2} = {result}"

        history.append(calculation)
