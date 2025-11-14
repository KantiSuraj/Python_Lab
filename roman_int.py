def roman_int(s:str)->int:
    n:int = len(s)
    s = s.upper()
    my_hash = {}
    my_hash["I"] = 1
    my_hash["V"] = 5
    my_hash["X"] = 10
    my_hash["L"] = 50
    my_hash["C"] = 100
    my_hash["D"] = 500
    my_hash["M"] = 1000
    ans:int = 0
    i:int = 0
    while i < n:
        if i + 1 < n and my_hash[s[i]] < my_hash[s[i+1]]:
            ans += (my_hash[s[i+1]] - my_hash[s[i]])
            i += 2
        else:
            ans += my_hash[s[i]]
            i += 1
    return ans

def main():
    s = input("enter the roman number")
    print(roman_int(s))

main()
