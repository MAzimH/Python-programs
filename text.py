x = "Good Morning"
y = '''Hi
My
Name
is
Azim'''

print(x)
print(type(x))
print(len(x))
print(x[3])
print(x[-2])
print(x[1:5])
print(x[5:])
print(x[:4])

for i in x:
    print(i)

print("ood"in x)
print("Food"in x)

print(x.upper())
print(x.lower())
y="   hello"
print(y.strip())
print(x.replace("Morning","Evening"))
print(x.split(" "))
print(x+y)
name="Azim"
age=22
z=f"My name is {name} and I am {age}"
print(z)
print(x.count("o"))
print(x.index("o"))

a = "python"
print(a[::-1])