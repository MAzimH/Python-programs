#OPERATORS

a = 10
b = 3

# 1. Arithmetic Operators
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a % b)
print(a // b)
print(a ** b)

# 2. Comparison Operators
print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a <= b)
print(a >= b)

# 3. Assignment Operator
a+=2

# 4. Logical Operators
print(a > 10 and b < 5)
print(a > 20 or b < 5)

# 5. Membership Operators
institute = "Futura Labs"
print("Labs" in institute)
print("z" not in institute)

#LIST

fruits = ["apple", "mango", "orange", "banana"]

# Accessing & Slicing
print(fruits[:-1])
print("apple" in fruits)

# Looping through a list
for item in fruits:
    print(item, end="/t")

# Modifying & Adding items
fruits[1] = "grapes"
fruits.append("kiwi")
fruits.insert(2, "strawberry")
print("Updated fruits:", fruits)

# Copying lists
fruits_copy1 = fruits.copy()
fruits_copy2 = list(fruits)

# Sorting
print(fruits.sort())
fruits.sort(reverse=True)

# Joining & Counting
combined = fruits_copy1 + fruits_copy2
print(combined)
print(combined.count("apple"))

fruits.extend(fruits_copy1)
print(fruits)

# Removing items
fruits.remove("banana")
fruits.pop()
fruits.pop(2)
del fruits[0]
print(fruits)

# Clearing and Deleting the list completely
fruits.clear()
print(fruits)
del fruits

#TUPLE

numbers = (1, 2, 3, 4, 5, 6, 7, 5)
single_item_tuple = (10,)

# Basics & Slicing
print(type(numbers))
print(len(numbers))
print(numbers[-4:-2])
print(10 not in numbers)

# Looping
for num in numbers:
    print(num, end="\t")
print()

# Updating a Tuple
temp_list = list(numbers)
temp_list.append(8)
numbers = tuple(temp_list)
print(numbers)

print(numbers.count(5))
print(numbers + single_item_tuple)
print(single_item_tuple *5)