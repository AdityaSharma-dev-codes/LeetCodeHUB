class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        
        smallest = smaller = float('inf')
        
        for i in range(len(nums)):
            
            if nums[i] <= smallest:
                smallest = nums[i]

            elif nums[i] <= smaller:
                smaller = nums[i]
            
            else:
                return True
        
        return False