def isMatch(s:str,p:str):
    if len(p) == 0:
        return len(s) == 0
    first_match:bool = False
    if(len(s) > 0 and (s[0] == p[0] or p[0] == '.')):
        first_match = True
    if(len(p) >= 2 and p[1] == '*'):
        not_take:bool = isMatch(s,p[2:])
        take:bool = first_match and isMatch(s[1:],p)
        return take or not_take
    else:
        return first_match and isMatch(s[1:],p[1:])

print(isMatch("abc", "c*a*b"))  # False
print(isMatch("aab", "c*a*b"))  # True
print(f"'abc' vs 'c*a*b': {isMatch('abc', 'c*a*b')}")  # False
print(f"'aab' vs 'c*a*b': {isMatch('aab', 'c*a*b')}")  # True
print(f"'aa' vs 'a': {isMatch('aa', 'a')}")            # False
print(f"'aa' vs 'a*': {isMatch('aa', 'a*')}")         # True
print(f"'ab' vs '.*': {isMatch('ab', '.*')}")         # True
