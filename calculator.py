# Python Calculator

operator = input("Please select an operator (+ - * ÷): ")
num1= float(input("Please enter the 1st number: "))
num2 = float(input("Please enter the 2nd number: "))

if operator == '+':
    result = num1 + num2
    print(round(result, 3))
elif operator == '-':
    result = num1 - num2
    print(round(result, 3))
elif operator == '*':
    result = num1 * num2
    print(round(result, 3))
elif operator == '÷' or '/':
    result = num1 / num2
    print(round(result, 3))
