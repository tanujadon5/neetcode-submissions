class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:

        r1,r2 = 0,0

        result = ""

        while(r1 < len(word1) and r2 < len(word2)):

            result += word1[r1]
            result += word2[r2]

            r1 += 1
            r2 += 1

        if(r2 != len(word2)):
            result += word2[r2:]
        elif(r1 != len(word1)):
            result += word1[r1:]

        return result

        