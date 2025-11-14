#Longest Substring Without Repeating Characters
def LongestSubstring(str):
    left = 0
    right = 0
    maxi = -1
    length = 0
    n =  len(str)
    myhash = [-1] * 256

    while right < n :
        if myhash[ord(str[right])] != -1:
            if myhash[ord(str[right])] >= left:
                left = myhash[ord(str[right])] + 1
        length = right - left + 1
        maxi = max(length,maxi)
        myhash[ord(str[right])] = right
        right += 1
    return maxi

str = input("Enter the string\n")
print(LongestSubstring(str))


# #Why hash[s[right]] >= left?
# This part checks whether the duplicate character lies inside the current active substring.

# left = start index of the current substring.

# If hash[s[right]] < left, it means the last occurrence of this character was in a previous partition, so it doesn’t affect us anymore.

# If hash[s[right]] >= left, then the duplicate is inside our current substring → so we must cut here and start a new partition.

# ord() can only take a single character as input. Providing a string with more than one character will result in a TypeError

# Constraints:

# 0 <= s.length <= 5 * 104
# s consists of English letters, digits, symbols and spaces. -> that's why hash 256