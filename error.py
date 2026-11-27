# try:
#     print("x"+5)
# except NameError:
#     print("Check the variable")
# except TypeError:
#     print("Check the data type")
# except:
#     print("There is an error")

# try:
#     x=5
#     print(x)
# except:
#     print("There is an error")
# else:
#     print("No error")
# finally:
#     print("Completed")

x=int(input("Enter a no. not equal to 10: "))
if x==10:
    raise Exception("Number should not be equal to 10, try another")
else:
    print("You entered the right number",x)