def isValid()->bool:
    s = input("Enter the parenthesis")
    n = len(s)
    stack = []
    for i in range(0 ,n):
        if(s[i] == "(" or s[i] == "{" or s[i] == "["):
            stack.append(s[i])
        else:
            if(len(stack) == 0):
                return False
            else:
                ch = stack[-1]
                stack.pop()
                if(ch == "(" and s[i] == ")" or ch == "{" and s[i] == "}" or ch == "[" and s[i] == "]" ):
                    continue
                else:
                    return False
    return not stack

if(isValid()):
    print("Valid")
else:
    print("Invalid")



