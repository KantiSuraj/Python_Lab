
#Break a list into chunks of size N
#my_list = [123,'abc',3.14,'d']
# chunk_size = 3
# result = []
# for i in range(0 ,len(my_list),chunk_size): # you jump by chunks, no overlaps. i= i+ chunk_size
#     chunk = my_list[i:i + chunk_size]
#     result.append(chunk)
# print(result)


#find cumulative sum of a list
# my_list1 = [10,20,70,50,60,30]
# result = 0 
# for i in range(0 , len(my_list1)):
#     result += my_list1[i]
# print(result)


#print duplicate  from a list of integer
# my_list = [20,10,10,20,30]
# result = []
# for i in range(0 , len(my_list)):
#     duplicate = my_list[i]
#     for j in range(i+1 ,len(my_list)-1):
#         if(my_list[i] == my_list[j]):
#             result.append(my_list[i])
# print(result)

#Reverse a list
# my_list = [123,'abc',3.14,'d']
# rev_list = []
# # length = len(my_list)
# # for i  in range(length-1 , -1,-1): #if 0 then it would't have gone 0 but to 1
# #     rev_list.append(my_list[i])
# # print(rev_list)
#-------------------------------------------------
# rev_list = my_list[::-1]
# print(rev_list)



#check is element exist
# element = int(input("Enter the element\n"))
# my_list = [123,254,314,547,786,97,3]
# found = False
# for i in range(0 ,len(my_list)):
#     if my_list[i] == element:
#         print("Element found")
#         found = True
#         break
# if not found:
#     print("Element not found")


# #split the array and add the first part to the end
# my_list = [1, 2, 3, 4, 5]
# split_index = 2
# first_part = my_list[:split_index]
# second_part = my_list[split_index:]
# result = second_part + first_part
# print(result)


#find the count of each element in an array
# my_list = [20,10,10,20,30,40,50,30,20]
# hash_map = {}
# for i in range(0 , len(my_list)):
#     element = my_list[i]
#     if element in hash_map:
#         hash_map[element] += 1
#     else:
#         hash_map[element] = 1
# print(hash_map)
#If we directly write hash_map[my_list[i]] += 1 raises a key error because 
# initially hash_map[20] not defined
    
            


#string[start : stop : step]
# start → where to start (can be blank)
# stop → where to stop (can be blank)
# step → how to move:
# + → forward
# - → backward



# #mixing of two strings
# str1 = "abc"
# str2 = "def"
# str2 = str2[::-1]
# result =""
# length = min(len(str1),len(str2))
# for i in range(0 , length):
#     result += str1[i] + str2[i]
# print(result)



#GCD of two numbers using functions
# def find_gcd(num1,num2):
#     small = min(num1,num2)
#     count = 1
#     gcd = 0
#     while count <= small:
#         if num1 % count == 0 and num2 % count == 0:
#             gcd = count
#         count += 1
#     return gcd
# (a x b) = gcd(a,b) * lcm(a,b)

# num1= int(input("Enter num1\n"))
# num2 = int(input("Enter num 2\n"))
# gcd = find_gcd(num1,num2)
# print(f"GCD is-> {gcd}")






