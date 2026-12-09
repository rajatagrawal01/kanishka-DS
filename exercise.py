# a=23
# b=34

# print("Value of a is :",a)
# print("Value of b is :",b)

# value=input("Enter a character: ")

# if(value>='A' and value<='Z'):
#     print("Uppercase")
# elif(value>='a' and value<='z'):
#     print("Lowercase")
# else:
#     print("Invalid Input")


# for i in range(2,11,2):
#     print(i)

# for i in range(1,6):
#     print(i*2)

# for i in range(1,11):
#     if(i%2==0):
#         print(i, " is even")
#     else:
#         print(i, " is odd")

# for i in range(1,101):
#     if(i%3==0 and i%5==0):
#         print(i)

for row in range(1,6):
    x=""
    for column in range(1,row+1):
        x=x+"*"
    print(x)