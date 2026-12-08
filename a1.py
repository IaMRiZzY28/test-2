def add(x,y):
    return x + y
def sub(x,y):
    return x - y
def mul(x,y):
    return x * y
def div(x,y):
    return x / y

try:
    num =input("operations (+,-,*,/): ")
    x = float(input("Enter first number: "))
    y = float(input("Enter second number: "))
    if num == '+':
        print(x,"+",y,"=", add(x,y))   
    elif num == '-':
            print(x,"-",y,"=", sub(x,y)) 
    elif num == '*':
            print(x,"*",y,"=", mul(x,y)) 
    if num == '/':
            print(x,"/",y,"=", div(x,y)) 
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")
        