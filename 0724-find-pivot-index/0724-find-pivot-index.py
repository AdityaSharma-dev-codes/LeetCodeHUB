class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        tot = sum(nums)
        ls = 0
        
        for i in range(len(nums)):
            rs = tot - ls - nums[i]
            
            if rs == ls:
                return i
            
            ls += nums[i]
        
        return -1