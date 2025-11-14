#Regular Expression
def is_Match(s:str,p:str)->bool:
    if len(p) == 0:
        if(len(s) ==0):
            return True
        return False
    first_match:bool = False
    if(len(s) > 0 and (s[0] == p[0] or p[0] == '.')):
        first_match = True
    if(len(p) > 2 and p[1] == '*'):
        take:bool = first_match and is_Match(s[1:],p)
        not_take:bool = is_Match(s,p[2:])
        return take or not_take
    else:
        return first_match and is_Match(s[1:] , p[1:])

print(is_Match("abc", "c*a*b"))  # False
print(is_Match("aab", "c*a*b"))  # True


#Longest substring Without repeating character

def Longest_substring(s:str)->int:
    my_hash = [-1]*256
    n = len(str)
    right = 0
    left = 0
    length = 0
    while(right < n):
        if(my_hash[ord(s[right])] != -1):
             if(my_hash[ord(s[right])] >= left):
                left = right + 1
        length =  max(length ,(right - left + 1))
        my_hash[ord(s[right])] = right
        right += 1
    return length 

str = input("Enter the string\n")
print(Longest_substring(str))

#Thousand seperator

def format(x:int):
    s = str(x)
    p = []
    while s:
        p.append(s[-3:])
        s = s[:-3]
    p.reverse()
    ans = ",".join(p)
    return ans
print(format(12345678))
    
