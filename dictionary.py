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