# age=12
# indian=True

# if(indian):
#     print("Eligible")
# elif(age==18):
#     print("Eligible for learning")
# else:
#     print("Not Eligible")

# num=int(input("Enter the number: "))

# if(num%2==0 ):
#     print("Even")
# else:
#     print("Odd")

# if(num%3==0 and num%5==0):
#     print("Divisible by both 3 and 5")
# elif(num%3==0 and num%5!=0):
#     print("Divisible by 3 and not 5")
# elif(num%3!=0 and num%5==0):
#     print("Divisible by 5 and not 3")
# else:
#      print("Not Divisible by 5 and 3")


day=int(input("Enter the day: "))

match day:
    case 0:
        print("Sunday")
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case _:
        print("Invalid day")
