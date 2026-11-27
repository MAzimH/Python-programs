import usermod
import math
import datetime

# print(usermod.add(7,5))
# print(usermod.pi)

# print(min(1,2,3,4))
# print(math.pi)
# print(math.factorial(5))

# x=datetime.datetime.now()
# print(x)
# print(x.strftime("%A"))
# print(x.strftime("%a"))
# print(x.strftime("%B"))
# print(x.strftime("%b"))
# print(x.strftime("%Y"))
# print(x.strftime("%y"))
# print(x.strftime("%d"))
# print(x.strftime("%j"))
# print(x.strftime("%I"))
# print(x.strftime("%M"))
# print(x.strftime("%S"))
# print(x.strftime("%f"))




#Find the area of a circle
def area_circle(radius):
    print(math.pi * (pow(radius,2)))

a = float(input("Enter the radius of the circle: "))
area_circle(a)



#Volume of cylinder
def vol_cylinder(radius,height):
    print(math.pi * (pow(radius,2)) * height)

a = float(input("Enter the radius of the cylinder: "))
b = float(input("Enter the height of the cylinder: "))
vol_cylinder(a,b)



#area of cylinder
def area_cylinder(radius,height):
    print((2 * math.pi * (pow(radius,2))) + (2 * math.pi * radius * height))

a = float(input("Enter the radius of the cylinder: "))
b = float(input("Enter the height of the cylinder: "))
area_cylinder(a,b)



#volume of cone
def vol_cone(radius,height):
    print(1/3 * math.pi * (pow(radius,2)) * height)

a = float(input("Enter the radius of the cone: "))
b = float(input("Enter the height of the cone: "))
vol_cone(a,b)