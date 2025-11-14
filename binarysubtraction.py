def hex_to_int(h):
    h = h.upper()
    value = 0
    for ch in h:
        if '0' <= ch <= '9':
            digit = ord(ch) - ord('0')
        else:  # 'A'-'F'
            digit = 10 + ord(ch) - ord('A')
        value = value * 16 + digit #hexadecimal multiply by consecutive power of 16
    return value


# Convert integer to hex manually (uppercase)
def int_to_hex(n):
    if n == 0:
        return '0'
    digits = []
    while n > 0:
        rem = n % 16
        if rem < 10:
            digits.append(chr(ord('0') + rem))
        else:
            digits.append(chr(ord('A') + rem - 10))
        n //= 16
    return ''.join(reversed(digits))


def subtract_hex(hex1, hex2):
    a = hex_to_int(hex1)
    b = hex_to_int(hex2)
    if a-b >= 0:
        return int_to_hex(a-b)
    else:
        return '-' + int_to_hex(b-a)
    
h1 = "A3"  # 163 decimal
h2 = "1F"  # 31 decimal
print(hex_to_int("A3")) # returns a integer
print(int_to_hex(163)) #return a string
#print(subtract_hex(h1,h2)) #return a hexadecimal value


#stack queue flaaten a 2d list



# | Function         | Description                                               | Example                          |
# | ---------------- | --------------------------------------------------------- | -------------------------------- |
# | `ord(character)` | Converts a character to its ASCII (Unicode) integer value | `ord('A') → 65`, `ord('0') → 48` |
# | `chr(number)`    | Converts a number (like 65) back to its character         | `chr(65) → 'A'`, `chr(48) → '0'` |



# | rem | Expression                                 | Result |
# | --- | ------------------------------------------ | ------ |
# | 10  | `ord('A') + (10 - 10) = 65 + 0 = 65 → 'A'` |        |
# | 11  | `ord('A') + (11 - 10) = 65 + 1 = 66 → 'B'` |        |
# | 12  | `ord('A') + (12 - 10) = 65 + 2 = 67 → 'C'` |        |
# | 13  | `ord('A') + (13 - 10) = 65 + 3 = 68 → 'D'` |        |
# | 14  | `ord('A') + (14 - 10) = 65 + 4 = 69 → 'E'` |        |
# | 15  | `ord('A') + (15 - 10) = 65 + 5 = 70 → 'F'` |        |
