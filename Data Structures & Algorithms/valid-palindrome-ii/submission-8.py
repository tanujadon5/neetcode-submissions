class Solution:

             
    def validPalindrome(self, s: str) -> bool:

        def is_palindrome(i: int, j: int) -> bool:
            return s[i:j+1] == s[i:j+1][::-1]
                

        left = 0
        right = len(s) - 1

        while(left <= right):

            if s[left] != s[right]:

                return is_palindrome(left + 1, right) or is_palindrome(left, right-1)

            left += 1
            right -= 1

        return True
                
        