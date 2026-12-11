# calculator


def add(a, b):
    return a + b

def multiply(a, b):
    return a*b

def divide(a, b):
    return a / b

def subtract(a, b):
    return a - b

while True:

    op= input('select function [+, -, *, /] or [x] to exit: ').lower()
    
    if op == 'x':
        print('Calculator Closed!')
        break

    elif op == '+':
        num1= int(input('Enter digit= '))
        num2= int(input('Enter digit= '))
        result= add(num1, num2)
        print(result)

    elif op=='-':
        num1= int(input('Enter digit= '))
        num2= int(input('Enter digit= '))
        result= subtract(num1, num2)
        print(result)

    elif op=='*':

        num1= int(input('Enter digit= '))
        num2= int(input('Enter digit= '))
        result= multiply(num1, num2)
        print(result)

    elif op=='/':

        try:
            num1= int(input('Enter digit= '))
            num2= int(input('Enter digit= '))

            result= divide(num1, num2)
            print(result)

        except ZeroDivisionError:
            print("ZeroDivisionError: Denominator must be a Number.")
    else:
        print("Please enter avalid argument!")