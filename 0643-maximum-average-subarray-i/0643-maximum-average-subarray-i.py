class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        if k == 1:
            return max(nums)

        avg = 0
        
        for i in range(k):
            avg += nums[i]

        tot = avg
        for i in range(k, len(nums)):
            tot = tot - nums[i - k] + nums[i]
            print(tot)
            if tot > avg:
                avg = tot
        
        return avg/k