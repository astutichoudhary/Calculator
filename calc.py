print("----Welcome to Calculator----")
print("Enter esc to exit calc")
a = float(input("Enter first number: "))
op = input("Enter operation(+,-,*,/) ")
b = float(input("Enter second number: "))

def calc():
    if op=="+":
        return a+b
    elif op=="-":
        return a-b
    elif op=="*":
        return a*b
    elif op =="/":
        if (b!=0):
            return a/b
        else:
            return("Invalid. Division by Zero is undefined.")
    else:
         print("Invalid operation.")
print(calc())