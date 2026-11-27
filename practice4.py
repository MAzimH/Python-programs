#Find the sum of first n natural numbers
# a = int(input("Enter your number: "))
# sum = 0

# for i in range(a+1):
#     sum += i
# print(sum)



# #Find the factorial of a number
# a = int(input("Enter your number: "))
# factorial = 1

# for i in range(1,a+1):
#     factorial *= i
# print(factorial)



# #Find the sum of even numbers in a range
# a = int(input("Enter your first number: "))
# b = int(input("Enter your second number: "))
# sum = 0

# if a%2 == 0:
#     for i in range(a,b+1,2):
#         sum += i
# else:
#     for i in range(a+1,b+1,2):
#         sum += i
# print(sum)



# #Check if a number is prime or not
# num = int(input("Enter a number: "))

# if num <= 1:
#     print(num,"is not a prime number.")
# else:
#     for i in range(2,num):
#         if num%i == 0:
#             print(num,"is not a prime number")
#             break;
#     else:
#         print(num,"is a prime number");



# #Display the fibonacci series upto n terms
# n = int(input("Enter the number of terms: "))
# a, b = 0, 1

# if n <= 0:
#     print("Please enter a positive integer.")
# elif n == 1:
#     print("Fibonacci series: ",a)
# else:
#     print("Fibonacci series: ")
#     for i in range(n):
#         print(a, end=" ")
#         a, b = b, a + b



# #Display the multiplication table of a number
# a = int(input("Enter a number to display its multiplication table: "))
# print("Multiplication Table of",a)
# for i in range(1, 11):
#     print(f"{a} x {i} = {a * i}")



# # #Display the star patterns (right angled, pyramid, diamond)
# rows = int(input("Enter the number of rows needed: "))
# print("Right-Angled Triangle")
# for i in range(1, rows + 1):
#     print("*" * i)
# print()

# print("Pyramid")
# for i in range(1, rows + 1):
#     print(" " * (rows - i) + "*" * (2 * i - 1))
# print()

# print("Diamond")
# for i in range(1, rows + 1):
#     print(" " * (rows - i) + "*" * (2 * i - 1))
# for i in range(rows - 1, 0, -1):
#     print(" " * (rows - i) + "*" * (2 * i - 1))
# print()



# #Check if a number is palindrome or not
# num = int(input("Enter a number: "))
# number = num
# reverse = 0
# if num<0:
#     print(number,"is not a palindrome")
# else:
#     while num > 0:
#         digit = num % 10
#         reverse = reverse * 10 + digit
#         num = num // 10

#     if number == reverse:
#         print(number,"is a palindrome.")
#     else:
#         print(number,"is not a palindrome.")



# #Check if a string is palindrome or not
# word = str(input("Enter a word: "))
# if word == word[::-1]:
#     print(word,"is a palindrome.")
# else:
#     print(word,"is not a palindrome.")


# # Hollow Diamond
# rows = int(input("Enter the number of rows needed: "))
# print(" " * (rows) + "*")
# for i in range(1, rows + 1):
#     print(" " * (rows - i) + "*" + " " * (2 * i - 1) + "*")
# for i in range(rows - 1, 0, -1):
#     print(" " * (rows - i) + "*" + " " * (2 * i - 1) + "*")
# print(" " * (rows) + "*")

# #Butterfly
# rows = int(input("Enter the number of rows needed: "))
# for i in range(1, rows + 1):
#     print("*" * i + " " * (2 * (rows - i)) + "*" * i)
# for i in range(rows - 1, 0, -1):
#     print("*" * i + " " * (2 * (rows - i)) + "*" * i)

# rows = int(input("Enter the number of rows needed: "))
# print("* " * (rows + 1))
# for i in range(rows, 0, -1):
#     print(" " * (rows - i) + "*" + " " * (2 * i - 1) + "*")
# print(" " * (rows) + "*")
# for i in range(1, rows + 1):
#     print(" " * (rows - i) + "*" + " " * (2 * i - 1) + "*")
# print("* " * (rows + 1))


# rows = int(input("Enter the number of rows needed: "))
# for i in range(rows, 0, -1):
#     if (i == rows):
#         print("* " * (rows +1))
#     else:
#         print(" " * (rows - i) + "*" + " " * (2 * i - 1) + "*")
# print(" " * (rows) + "*")
# for i in range(1, rows + 1):
#     if (i == (rows)):
#         print("* " * (rows +1))
#     else:
#         print(" " * (rows - i) + "*" + " " * (2 * i - 1) + "*")



# #Find the factorial of a number
# def factorial(x):
#     fact = 1

#     for i in range(1,x+1):
#         fact *= i
#     print(fact)

# a = int(input("Enter your number: "))
# factorial(a)



# rows = int(input("Enter the number of rows needed: "))
# for i in range(rows, 0, -1):
#     if (i == rows):
#         print("*" * (rows * 2))
#     else:
#         print("*" * i + " " * (2 * (rows - i)) + "*" * i)
# for i in range(1, rows + 1):
#     if (i == (rows)):
#         print("*" * (rows * 2))
#     else:
#         print("*" * i + " " * (2 * (rows - i)) + "*" * i)



def two_hollow_diamond(rows=7, gap=3):
    outer=rows-1
    inner=outer-gap

    for i in range(-outer,outer+1):
        for j in range(-outer,outer+1):
            distance=abs(i)+abs(j)
            if distance==outer or distance==inner:
                print("*", end="")
            else:
                print(" ", end="")
        print()

two_hollow_diamond()