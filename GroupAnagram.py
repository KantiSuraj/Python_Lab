class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        anagram = {}  # normal dictionary
        for s in strs:
            key = "".join(sorted(s))
            if key not in anagram:
                anagram[key] = []  # create a new list for this key
            anagram[key].append(s)
        return list(anagram.values())

# Example Usage:
solver = Solution()
input_strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
output = solver.groupAnagrams(input_strs)
print(output)
# Expected Output: [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]

# key = "".join(sorted(s)): sorts the characters in each word → same key for all anagrams.
# if key not in anagram: ensures a new list is created only once.
# anagram[key].append(s) adds each word to its corresponding group.
# Finally, list(anagram.values()) gives all grouped lists of anagrams.