class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        
        ans = [0]*2*len(nums)
        print(len(ans))

        for i in range(len(nums)):
            # print(ans[i],nums[i])
            ans[i] = nums[i]

            print(ans[i],nums[i])

        i = len(nums)

        for j in range(len(nums)):
            ans[i+j] = nums[j]

        return ans
            

            
        