x = int(input("Enter a number: "))

if x%3 == 0 and x%5 == 0:
    print(x,"is divisible by both 3 & 5")
elif x%3 == 0 and x%5 != 0:
    print(x,"is divisible by 3 but not 5")
elif x%3 != 0 and x%5 == 0:
    print(x,"is divisible by 5 but not 3")
else:
    print(x,"is neither divisible by 3 nor 5")