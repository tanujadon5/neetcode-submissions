class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash1 = {}
        hash2 = {}

        if(len(s) != len(t)):
            return False

        for i in s :
            if hash1.get(i) == None:
                hash1[i] = 1
            else:
                hash1[i] += 1

        for j in t :
            if hash2.get(j) == None:
                hash2[j] = 1
            else:
                hash2[j] += 1

        if(hash1 != hash2):
            return False
        
        return True
            
        




        