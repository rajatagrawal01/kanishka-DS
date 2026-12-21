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

# for row in range(1,6):
#     x=""
#     for column in range(1,row+1):
#         x=x+"*"
#     print(x)

nums2=[34,34,0,456,457,47,0,47,3,0,5700,58,345,0,45,235,234,234,234,234]
# ========================================================================
# duplicate=[]
# for i in range(len(nums2)):
#     for j in range(i+1,len(nums2)):
#         if(nums2[i]==nums2[j]):
#             already_added=False
#             for d in duplicate:
#                 if d == nums2[i]:
#                     already_added = True
#                     break

#             if not already_added:
#                 duplicate += [nums2[i]]

# print(duplicate)
# ========================================================================
# highest=0
# for i in range(len(nums2)):
#     if(nums2[i]>highest):
#         highest=nums2[i]
# print(highest)

# lst=['Apple','Banana','Kiwi']
# for fruits in lst:
#     print(fruits)

# Prime Number=============================================================

num=int(input("enter the number:"))
if(num<0):
     print("negative numbers are not a prime number")
elif(num == 1):
    print("neither prime nor composite number ")
else:
    for i in range(2,num):
        if(num%i==0):
            print("Not prime")
            break
    else:
        print("Prime")