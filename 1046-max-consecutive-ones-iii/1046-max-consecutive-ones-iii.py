class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        maximum = 0
        l, r = 0, 0
        zeroes = 0

        for r in range(len(nums)):
            if nums[r] == 0:
                zeroes += 1
            
            while zeroes > k:
                if nums[l] == 0:
                    zeroes -= 1
                l += 1
            
            maximum = max(maximum, r - l + 1)
        
        return maximum