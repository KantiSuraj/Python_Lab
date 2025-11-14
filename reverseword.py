class Solution:
    def reverseWords(self, s: str) -> str:
        l:int = 0
        r:int = len(s)-1
        ans:str=""
        while l <= r and s[l] == ' ':
            l = l+1
        while r >= l and s[r] == ' ':
            r = r-1
        h:int = r
        while r >= l :
            if s[r] == ' ':
                ans = ans + s[r+1:h+1] + " "
                while r >= l and s[r] == ' ':
                    r = r -1
                h = r 
            r = r -1
        ans = ans + s[l:h+1]
        return ans

obj = Solution()
print(obj.reverseWords("Suraj Kanti Dey"))

            