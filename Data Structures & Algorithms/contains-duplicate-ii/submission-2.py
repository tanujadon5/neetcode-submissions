class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        
        keep = set()
        left = 0

        for right in range(len(nums)):

            # print(left,right,keep)

            if nums[right] in keep:
                return True

            if nums[right] not in keep:
                keep.add(nums[right])

            if abs(right - left) >= k:
                keep.remove(nums[left])
                left += 1

        return False