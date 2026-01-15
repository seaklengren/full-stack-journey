# Calculator Program

operator = input("Enter the Operator:(+, -, *, /): ")
num1 = float(input("Enter your first number: "))
num2 = float(input("Enter your seconde number: "))

if operator == '+':
    result = num1 + num2
    print(round(result,3))
elif operator == '-':
    result = num1 - num2
    print(round(result,3))
elif operator == '*':
    result = num1 * num2
    print(round(result,3))
elif operator == '/':
    result = num1 / num2
    print(round(result,3))
else:
    print(f'Your {operator} is not a valid operator.')