str = input("Enter expression: [x (+,-,*,/) y]\n ")

if('+' in str):
    case = 1
    list = str.split("+")
elif('-' in str):
    case = 2
    list = str.split("-")
elif('*' in str):
    case = 3
    list = str.split("*")
elif('/' in str):
    case = 4
    list = str.split("/")
else:
    print("invalid expression.")

x = float(list[0])
y = float(list[1])
def result():
    if(case == 1):
        return(x+y)
    elif(case == 2):
        return(x-y)
    elif(case == 3):
        return(x*y)
    elif(case == 4):
        return(x/y)
    else:
        return("Invalid.")
print(result())