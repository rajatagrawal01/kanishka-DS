# dictionary={
#     "name":"kanishka jha",
#     "subjects":["physics","chemistry"]
# }
# print(dictionary["subjects"][1])

# student1={
#     "key1":"value1",
#     "key2":"value2"
# }
# student2=dict(key1="value1",key2="value2")
# student3={}

# print("Using Brackets: ",student1)
# print("Using Keyword: ",student2)
# print("Empty Dictionary: ",student3)

dictionary={
    "name":"kanishka jha",
    "city":"Jhabua"
}
# print("Before Operation: ",dictionary)

# Read==================================
# print("Using sq brackets: ",dictionary["name"])
# print("Using get method: ",dictionary.get("name"))
# print("Using get method: ",dictionary.get("mob"))

# Create==================================
dictionary["mob"]=9875852444

# Update==================================
# dictionary["city"]="Indore"

# Delete==================================
# 1
# dictionary.pop("city")
# 2
# del dictionary["city"]
# 3
# dictionary.clear()

# print("After Operation: ",dictionary)


# Printing keys
# print(dictionary.keys())

# Printing Values
# print(dictionary.values())

# Printing items
# print(dictionary.items())

# print("Before Operation: ",dictionary)
# keyss=["name","city","mob"]
# values=[]
# for key in keyss:
#     values.append(dictionary[key])
#     # print(dictionary[key])

# print(values)


# if(n%2!=0):
#     print("Weird")
# else:
#     if(n>=2 and n<=5):
#         print("Not Weird")
#     elif(n>=6 and n<=20):
#         print("Weird")
#     elif(n>20):
#         print("Not Weird")

student={
    "aarav":`98`,
    "mohit":89,
    "diya":88,
    "sneha":66,
    "bhumika":78
}
keyss=[]
marks=[]
for i in student:
    keyss.append(i)
for key in keyss:
    marks.append(student[key])
print(marks)