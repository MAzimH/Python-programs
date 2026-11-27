x={"name":"John","age":30,"course":"DA"}

print(x["course"])
print(x.get("age"))
print(x.keys())
print(x.values())
print(x.items())

for i in x:
    print(i)
for i in x:
    print(x[i])
for i in x.keys():
    print(i)
for i in x.values():
    print(i)
for i in x.items():
    print(i)

print("name" in x)
print("city" not in x)

x["age"]=25
x.update({"age":30})

x["city"]="Ernakulam"
x.update({"skill":"Python"})

y=x.copy()
z=dict[x]

x.pop("city")
x.popitem()

del x["place"]
x.clear()
del x