class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        tot = sum(nums)
        l = 0

        for i in range(len(nums)):
            r = tot - l - nums[i]
            
            if r == l:
                return i
            
            l += nums[i]
        
        return -1