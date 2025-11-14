#Given two arrays count all pairs whose sum is an odd number

def count_pair_odd(list1 ,list2):
    count  = 0
    odd_count_list1 = 0
    even_count_list1 = 0

    odd_count_list2 = 0
    even_count_list2 = 0

    # For list 1
    for i in range(0,len(list1)):
        if list1[i] % 2 == 0:
            even_count_list1 += 1
        else:
            odd_count_list1 += 1
    
    #For list 2
    for i in range(0,len(list2)):
        if list2[i] % 2 == 0:
            even_count_list2 += 1
        else:
            odd_count_list2 += 1

    count = (odd_count_list1* even_count_list2) + (odd_count_list2* even_count_list1)
    return count

list1 = [9,14,6,2,11]
list2 = [8,4,7,20]

print(count_pair_odd(list1,list2))

