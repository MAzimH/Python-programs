# # Print multiplication table from 1 to 10
# for i in range(1, 11):
#   for j in range(1, 11):
#     print(i*j, end="\t")
#   print()



# # Write a function to generate the Fibonacci sequence up to a specified number n. Use a loop to print the sequence.
# def fibonacci(n):
#   a, b = 0, 1
#   while a <= n:
#     print(a, end=" ")
#     a, b = b, a + b

# a = int(input("Enter your number: "))
# fibonacci(a)



# Write a function to check if a given string is a palindrome (reads the same backward as forward).
# def palindrome(w):
#     word = w.lower().strip()
#     if word == word[::-1]:
#         print(word,"is a palindrome.")
#     else:
#         print(word,"is not a palindrome.")

# a = str(input("Enter a word: "))
# palindrome(a)



# # Create a function that checks whether a given number is prime or not. Return True if it's prime, otherwise False
def is_prime(num):
  if num <= 1:
    return False
  else:
    for i in range(2,num):
        if num%i == 0:
            return False
    else:
        return True

n = int(input("Enter a number: "))
print(is_prime(n))



# # Create a function that takes a string as input and returns the number of vowels in the string.
# def count_vowels(text):
#   vowels = "aeiouAEIOU"
#   count = 0
#   for char in text:
#     if char in vowels:
#       count += 1
#   return count

# a = str(input("Enter a word: "))
# print(count_vowels(a))