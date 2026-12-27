class Solution:
    def scoreOfString(self, s: str) -> int:
        op = 0

        for i in range(1,len(s)):
            op += abs(ord(s[i-1]) - ord(s[i]))

        return op



        