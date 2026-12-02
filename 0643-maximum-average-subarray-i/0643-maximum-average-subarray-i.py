class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        avg = sum(nums[:k])

        tot = avg
        for i in range(k, len(nums)):
            tot = tot - nums[i - k] + nums[i]
            print(tot)
            if tot > avg:
                avg = tot
        
        return avg/k