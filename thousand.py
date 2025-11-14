def format_number(x):
    s = str(x)
    p =[]
    while s:
        p.append(s[-3:]) # s[-3:] = “3 characters but from the last.”
        s = s[:-3] #s[:-3] = “all characters except the last 3.”
    p.reverse()
    ans = ",".join(p)
    return ans
print(format_number(1234))


s = "GeeksforGeeks"
print(s[1:4])    # characters from index 1 to 3
print(s[:3])     # from start to index 2
print(s[3:])     # from index 3 to end
print(s[-3:])    # last 3 indexes
print(s[:-3])    # except last 3 index
print(s[::-1])   # reverse string


