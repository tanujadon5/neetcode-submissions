class Solution:
    def isPalindrome(self, s: str) -> bool:

        result = ""

        for i in s:
            if i.isalnum():
                result += i.lower()

        result = "".join(result.split())

        low = 0
        high = len(result) - 1

        while(low <= high):
            print(result[low],result[high])
            if result[low] != result[high]:
                return False
            
            low += 1
            high -= 1

        return True
        