# age=12
# indian=True

# if(indian):
#     print("Eligible")
# elif(age==18):
#     print("Eligible for learning")
# else:
#     print("Not Eligible")

num=int(input("Enter the number: "))

# if(num%2==0 ):
#     print("Even")
# else:
#     print("Odd")

if(num%3==0 and num%5==0):
    print("Divisible by both 3 and 5")
elif(num%3==0 and num%5!=0):
    print("Divisible by 3 and not 5")
elif(num%3!=0 and num%5==0):
    print("Divisible by 5 and not 3")
else:
     print("Not Divisible by 5 and 3")

     
