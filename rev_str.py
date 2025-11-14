def reverse_string(s):
    if len(s) == 0:
        return ''
    return reverse_string(s[1:]) + s[0]

s = input("Enter a string: ")
print(reverse_string(s))

# Enter a string: Suraj Kanti Dey
# -> yeD itnaK jaruS