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