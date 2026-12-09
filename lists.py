# empty_list=[]
# number_list=[23,435,68,56,454]
# mixed_list=[1,2,3,"Heelo",True]
# seq_list=list(range(1,11))

# print("Empty List",empty_list)
# print("number_list",number_list)
# print("mixed_list",mixed_list)
# print("seq_list",seq_list)

# oneToHundred=[]

# for i in range(1,101):
#     oneToHundred.append(i)


nums=[34,456,457,47,3,34,57,58,345,456]

# print(nums)
# for i in range(10):
#     print(nums[i])
# print("Old: ",nums)
# nums[3]=44
# print("New: ",nums)


# nums2=[34,456,457,47,3,34,57,58,345,456,345,235,234,234]

# length=len(nums2)
# print("Length of list ums 2",length)

# for i in range(len(nums2)):
#     print(nums2[i])

nums2=[34,456,457,47,3,34,57,58,345,456,345,235,234,234]
for i in range(len(nums2)):
    if(nums2[i]%2 == 0):
        print("even number",nums2[i])
    
