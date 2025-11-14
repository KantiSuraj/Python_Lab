def dec_bin():
    num = int(input("Enter the num\n"))
    binary_num = ""
    while (num > 0 ):
        bit = num%2
        binary_num = str(bit) + binary_num
        num = num // 2  # Use integer division
    print(f"Binary-> {binary_num}")

def dec_hex():
    num = int(input("Enter the num\n"))
    hex_digits = "0123456789ABCDEF"
    hex_num = ""
    while (num > 0 ):
        bit = num%16
        hex_num = hex_digits[bit] + hex_num
        num = num // 16  # Use integer division
    print(f"Hexadecimal-> 0x{hex_num}")

def dec_oct():
    num = int(input("Enter the decimal num\n"))
    octal_num = ""
    while(num > 0):
        bit = num % 8
        octal_num = str(bit) + octal_num
        num = num // 8
    print(f"Octal numner->0o{octal_num}")

#####################################################
def hex_bin(num):
    #num = input("Enter the num\n")
    hex_to_binary_map = {
    '0': '0000', '1': '0001', '2': '0010', '3': '0011',
    '4': '0100', '5': '0101', '6': '0110', '7': '0111',
    '8': '1000', '9': '1001', 'A': '1010', 'B': '1011',
    'C': '1100', 'D': '1101', 'E': '1110', 'F': '1111'
    }
    bin_str = ""
    for i in range(0 , len(num)):
        bin_str = bin_str + hex_to_binary_map[num[i]]
    print(f"Binary-> {bin_str}")
    return bin_str

def oct_bin():
    oct = int(input("Enter the octal"))
    oct_to_binary_map = {
        0 : '000', 1 : '001' , 2 : '010' , 3 : '011',
        4 : '100', 5 : '101',  6 :'110' , 7 : '111' 
    }

    bin_str = ""
    while oct > 0:
        key = oct % 10
        if key > 7:
            print("❌ Invalid octal digit detected!")
            return
        bin_str = oct_to_binary_map[key] + bin_str
        oct = oct // 10
    print(bin_str)
    return bin_str
#####################################################

def bin_dec():
    num = input("Enter the num in hexadecimal\n")
    binary = hex_bin(num)
    decimal = 0
    power = 0
    for bit in reversed(binary):
        if bit == '1':
            decimal += 2 ** power
        power += 1
    return decimal

    print(f"Decimal -> {decimal}")


def hex_to_dec(h):
    h = h.upper()
    value = 0
    for ch in h:
        if '0' <= ch <= '9':
            digit = ord(ch) - ord('0')
        else:  # 'A'-'F'
            digit = 10 + ord(ch) - ord('A')
        value = value * 16 + digit #hexadecimal multiply by consecutive power of 16
    return value

def oct_to_dec():
    #Octal 157
    # 1×8² + 5×8¹ + 7×8⁰ = 64 + 40 + 7 = 111
    octal = int(input("Enter the number"))
    decimal = 0
    power = 0
    while octal > 0:
        digit = octal % 10
        decimal += digit * 8 ** power
        power += 1
        octal = octal // 10
    print(decimal)
    return decimal


dec_hex()


        



