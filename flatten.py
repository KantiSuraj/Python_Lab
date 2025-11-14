def flatten(arr:list,result:list):
    for element in range(0,len(arr)):
        if type(arr[element]) != list:
            result.append(arr[element])
        else:
            flatten(arr[element],result)
    
arr= [1,[2,7,[3,4,5,[7,8,9],10],11,12],13,[14,15]]
result = []
flatten(arr,result)
print(result)
# we need to make this user define