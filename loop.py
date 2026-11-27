# #while loop
# i=1
# while i<=10:
#     print(i)
#     i+=1

# #break
# i=1
# while i<=10:
#     print(i)
#     if i==5:
#         break
#     i+=1

# #continue
# i=0
# while i<10:
#     i+=1
#     if i==7:
#         continue
#     print(i)

# #print the even nummbers between two numbers
# a = int(input("Enter your first number: "))
# b = int(input("Enter your second number: "))

# i=a
# while i<=b:
#     if i%2 == 0:
#         print(i)
#     i+=1


# #Find the sum of first n natural numbers
# a = int(input("Enter your number: "))

# sum=0
# i=1
# while i<=a:
#     sum+=i
#     i+=1
    
# print(sum)



# #for loop
# for i in range(1,11,2):
#     print(i)

# #break
# for i in range(11):
#     print(i)
#     if i==5:
#         break

# #continue
# for i in range(11):
#     if i==5:
#         continue
#     print(i)

# #skip
# for i in range(11):
#     pass

# #nested for loop
# x=[1,2,3]
# y=['a','b','c']
# for i in x:
#     for j in y:
#         print(i,j)

for i in range(10,0,-1):
    print(i)