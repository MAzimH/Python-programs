a = int(input("Enter your first number: "))
b = int(input("Enter your second number: "))
operator = str(input("Enter your desired operation (add/subtract/multiply/divide): "))

if operator == "add":
    print(a,"+",b,"=",a+b)
elif operator == "subtract":
    print(a,"-",b,"=",a-b)
elif operator == "multiply":
    print(a,"X",b,"=",a*b)
else:
    print(a,"/",b,"=",a/b)