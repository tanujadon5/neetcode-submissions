class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        hash = {}

        for i in range(0, len(nums)):
            if hash.get(nums[i]) == None:
                hash[nums[i]] = 1
            
            else:
                return True
        
        return False
        