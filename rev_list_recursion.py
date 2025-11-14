def rev_list(i:int,arr:list,ans:list,n:int):
    if(i == n-1):
        ans.append(arr[n-1])
        return 
    rev_list(i+1,arr,ans,n)
    ans.append(arr[i])
    return

arr = [1,2,3,4,5,6,7,8]
n = len(arr)
ans = []

rev_list(0,arr,ans,n)
print(ans)