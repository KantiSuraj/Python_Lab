# Problem Statement: Valid Subsequence
# Given two non-empty strings, string and sequence, write a function that determines whether the sequence is a valid subsequence of the string.

# A subsequence of a string is a new string that is formed from the original string by deleting some (can be none) of the characters without disturbing the relative positions of the remaining characters.
# In other words, you must be able to find all the characters of sequence within string, in the same order that they appear in sequence.


# Example 1:
# string: "abcde"
# sequence: "ace"
# Output: True
# (Explanation: 'a', 'c', and 'e' all appear in "abcde" in that order.)

# Example 2:
# string: "programming"
# sequence: "prom"
# Output: True
# (Explanation: 'p', 'r', 'o', and 'm' appear in order.)

# Example 3:
# string: "abcde"
# sequence: "aec"
# Output: False
# (Explanation: Although 'a', 'e', and 'c' are all in the string, they do not appear in that order. The 'c' comes before the 'e'.)

# Example 4:
# string: "clcoding"
# sequence: "coding"
# Output: True
# Example 5:
# string: "clcoding"
# sequence: "cxoding"
# Output: False
# (Explanation: The character 'x' is not in the string.)


def subsequence(str1:str,str2:str):
    str1 =str1.replace(" ","").lower()
    str2 = str2.replace(" ","").lower()
    n:int = len(str1)
    m:int = len(str2)
    i:int =0
    j:int =0
    while(i < n and j < m):
        if str1[i] == str2[j]:
            j += 1
        i += 1
    if j == m:
        print("Valid Subsequence")
    else:
        print("Invalid Subsequence")

string = "abcde"
sequence ="aec"

string = "programming"
sequence ="prom"

subsequence(string,sequence)
