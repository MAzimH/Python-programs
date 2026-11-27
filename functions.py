# def displayName():
#     print("Azim")
# displayName()
# displayName()

# def paramarg(x,y):
#     print(x+y)
# paramarg(10,20)

# def arb(*x):
#     print(x[2])
# arb(10,20,30,40)

# def keyarg(x,y,z):
#     print(x-y)
# keyarg(y=10,z=20,x=5)

# def arbkey(**x):
#     print(x["b"])
# arbkey(a="apple",b="banana")

# def defparam(x="John"):
#     print("Name:",x)
# defparam("Kevin")
# defparam()



# def factorial(n):
#     if n == 0:
#         return 1
#     else:
#         return n * factorial(n - 1)


# result = factorial(5)
# print(result)



# x = lambda a,b: a+b
# print(x(10,15))

# x = ["apple","orange","kiwi"]
# y = []
# for i in x:
#     y.append(i.upper())
# print(y)

# z = list(map(lambda i:i.upper(),x))
# print(z)

# a = [1,2,3,4,5,6,7]
# b = list(filter(lambda i: i>3, a))
# print(b)



#Find the even number only from a list
a = [1,2,3,4,12,11,6,7]
b = list(filter(lambda i: i%2==0, a))
print(b)


#Square the numbers from a list
a = [1,2,3,4,12,11,6,7]
b = list(map(lambda i: i**2, a))
print(b)


#Find the length of strings from a list
a = ["apple","orange","kiwi"]
b = list(map(lambda i: len(i), a))
print(b)


#Double the odd number only from a list
a = [1,2,3,4,12,11,6,7]
b = list(filter(lambda i: i%2!=0, a))
c = list(map(lambda i: 2*i, b))
print(c)


#Find the palindrome strings from a list
words = ["Level", "Python", "Radar", "Code", "Madam", "Stats"]
palindromes = list(filter(lambda w: w.lower() == w.lower()[::-1], words))
print(palindromes)