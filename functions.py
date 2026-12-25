# a=23

# def evenOdd(x):
#     if(x%2==0):
#         print(x," is even")
#     else:
#         print(x," is odd")

# evenOdd(a)

# Non-returning functions===================================================
# def addition(a,b):
#     print("Non-returning function",a+b)

# addition(23,37)

# Return type functions=====================================================
# def summation(a,b):
#     return (a+b)


# print(summation(23,37))

# No Argument functions=====================================================

# def greet1():
#     print("Hello and Welcome")
# greet()

# Single Argument functions=====================================================
# def greet2(name):
#     print("Hello and Welcome",name)
# greet("Kanishka")

# Multi Argument functions=====================================================
# def greet3(name,city):
#     print("Hello and Welcome",name,"You live in ",city)
# greet("Kanishka","Indore")

# Default Argument functions===================================================
# def greet4(name="Guest"):
#     print("Hello and Welcome",name)

# greet4()
# greet4("Kanishka")

# Indefinite Argument functions===================================================
# ===============================List====================================
# def add(*values):
#     sum=0
#     for i in values:
#         sum+=i
#     print(sum)
#     print(values)
# add(23,37)
# add(23,37,58,110)

# ===============================Dic====================================
# def students(**names):
#     print(names)

# students(stu1="Kanishka",stu2="Rajat",stu3="Kanu")

# Keyword Argument functions===================================================

# def greet5(name,age,city):
#     print("Hello ",name,"Your age is ",age,"Your city is ",city)

# greet5(city="Indore",name="Kani",age=22)

# Types of variables:
# Global Variable

# glbl=10

# def change():
#     local=20
#     print("Inside function ",local)
# change()

# print(glbl)
# print(local)

# Recursive functions===================================================
# def numbers(start):
#     if start>5: # Base condition
#         return
#     print(start)
#     numbers(start+1) #Recursive call
    
# numbers(1)

# def fun(n):
#     if n==0:
#         return
#     print(n)
#     fun(n-1)
#     print(n)
# fun(3)

# def calc_factorial(n):
#     if n == 1 or n == 0:
#         return 1
#     return n * calc_factorial(n-1)
# print(calc_factorial(6))

# def calc_sum(n):
#     if( n == 0):
#         return 0
#     return n + calc_sum(n-1)
# print(calc_sum(5))
    

