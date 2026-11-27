# Count the no. of vowels and consonants in a sentence.
sentence = str(input("Enter a sentence: "))
count_v = 0
count_c = 0
vowels = ["a","e","i","o","u"]

for i in sentence.strip().lower():
    if i in vowels:
        count_v += 1
    else:
        count_c += 1

spaces = 0
for i in sentence:
    if i == " ":
        spaces += 1
count_c -= spaces

print("No of vowels:", count_v)
print("No of consonants:", count_c)



# Count the total no. of digits in a number.
num = int(input("Enter a number: "))
n = abs(num)
count = 0

if n == 0:
    count = 1
else:
    while n > 0:
        count += 1
        n //= 10

print("Total digits:", count)



# Find largest and smallest digit in a number.
num = int(input("Enter a number: "))
n = abs(num)

if n == 0:
    largest = smallest = 0
else:
    largest = 0
    smallest = 9
    while n > 0:
        digit = n % 10
        if digit > largest:
            largest = digit
        if digit < smallest:
            smallest = digit
        n //= 10

print("Largest digit:", largest)
print("Smallest digit", smallest)



# Remove the duplicates from a list without using set method.
items = [1, 2, 2, 3, 4, 4, 5, 1]
unique_list = []

for i in items:
    if i not in unique_list:
        unique_list.append(i)

print("List without duplicates:", unique_list)



# Given a list of integers, move all even numbers to the beginning and odd numbers to the end of the list.
numbers = [12, 7, 9, 24, 3, 18, 5, 10]
evens = []
odds = []

for num in numbers:
    if num % 2 == 0:
        evens.append(num)
    else:
        odds.append(num)

result = evens + odds
print("Reordered list:", result)



# Write a recursive function that calculates the sum of numbers from 0 to 10
def recursive_sum(n):
    if n <= 0:
        return 0
    return n + recursive_sum(n - 1)

print("Sum from 0 to 10:", recursive_sum(10))



# Find the largest number from a list
numbers = [34, 89, 12, 99, 45, 67]
largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("Largest number:", largest)



# Check weather a year is leap year or not
year = int(input("Enter a year: "))
if (year%4 == 0 and year%100 != 0) or (year%400 == 0):
    print(year,"is a leap year")
else:
    print(year,"is not a leap year")