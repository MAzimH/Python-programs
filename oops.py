# class Sample:
#     x="Azim"
# obj=Sample()
# obj2=Sample()
# print(obj.x)
# del obj


# class Person:
#     def __init__(self,name,age):
#         self.fname=name
#         self.fage=age
#     def display(self):
#         print("My name is",self.fname)
# obj=Person("Azim",22)
# obj.display()
# print(obj.fname)


# #Inheritance
# class Person:
#     def __init__(self,name,age):
#         self.fname=name
#         self.fage=age
#     def display(self):
#         print("My name is",self.fname)

# class Student(Person):
#     pass
# obj=Student("Rahul",18)
# obj.display()


#Polymorphism
class Car:
  def __init__(self, brand, model):
    self.brand = brand
    self.model = model

  def move(self):
    print("Drive!")

class Boat:
  def __init__(self, brand, model):
    self.brand = brand
    self.model = model

  def move(self):
    print("Sail!")

class Plane:
  def __init__(self, brand, model):
    self.brand = brand
    self.model = model

  def move(self):
    print("Fly!")

car1 = Car("Ford", "Mustang")       #Create a Car object
boat1 = Boat("Ibiza", "Touring 20") #Create a Boat object
plane1 = Plane("Boeing", "747")     #Create a Plane object

for x in (car1, boat1, plane1):
  x.move()