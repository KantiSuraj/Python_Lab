def parse_string(s:str,keys):
    
    values = s.split(" ")
    mydict = {}
    for i in range(0 , len(keys)):
        mydict[keys[i]] = values[i]
    return mydict

keys = ["first_name","lastname","id"]
print(parse_string("suraj kanti 350 ",keys))
