# Bitwise operation implementation

def bitwise_and(a, b):
    result = 0
    bit = 1
    while a > 0 or b > 0:
        a_bit = a % 2 # get last bit
        b_bit = b % 2
        if a_bit == 1 and b_bit == 1:
            result += bit
        a //= 2 #floor division
        b //= 2
        bit = bit * 2
    return result

def bitwise_or(a, b):
    result = 0
    bit = 1
    while a > 0 or b > 0:
        a_bit = a % 2
        b_bit = b % 2
        if a_bit == 1 or b_bit == 1:
            result += bit
        a //= 2
        b //= 2
        bit = bit * 2
    return result

def bitwise_xor(a, b):
    result = 0
    bit = 1
    while a > 0 or b > 0:
        a_bit = a % 2
        b_bit = b % 2
        if (a_bit == 1 and b_bit == 0) or (a_bit == 0 and b_bit == 1):
            result += bit
        a //= 2
        b //= 2
        bit = bit * 2
    return result

def bitwise_not(a):
    result = 0
    bit = 1
    while a > 0:
        a_bit = a % 2          
        if a_bit == 0:         # flip it
            result += bit      
        # if bit was 1, we add nothing because flip to 0
        a //= 2
        bit *= 2
    return result


a = 12  # 1100
b = 5   # 0101

print("AND :", bitwise_and(a, b))   # 1100 & 0101 = 0100 = 4
print("OR  :", bitwise_or(a, b))    # 1100 | 0101 = 1101 = 13
print("XOR :", bitwise_xor(a, b))   # 1100 ^ 0101 = 1001 = 9
print("NOT :",bitwise_not(a))  # ~1100 = 0011 = 3
