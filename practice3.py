#Grade Calculator
score = int(input("Enter your score: "))

if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
else:
    print("Grade: F")

#Ticket Pricing
age = int(input("Enter your age: "))
is_student = input("Are you a student? (yes/no): ")

if age < 12:
    price = 150
elif age <= 60:
    if is_student == "yes":
        price = 200
    else:
        price = 250
else:
    price = 180

print(f"Ticket price: ₹{price}")