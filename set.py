x={"apple","orange","cherry","kiwi","apple","berry"}
print(x)
print(type(x))
print(len(x))

#accessing elements
print("apple" in x)
print("grapes" not in x)
for i in x:
    print(i)

x.add("grapes")
print(x)
y={"strawberry","mulberry"}
x.update(y)
print(x)
z=x.copy()
print(z)

x.remove("orange")
print(x)
x.discard("orange")
print(x)

#joining methods
a={1,2,3,4,5}
b={2,3,6,7,8}
c=a.union(b) #|
print(c)
d=a.intersection(b) #& #intersection_update()
print(d)
e=a.difference(b) #- #difference_update()
print(e)
f=a.symmetric_difference(b) #^ #symmetric_difference_update()
print(f)

x.clear()
print(x)
del x