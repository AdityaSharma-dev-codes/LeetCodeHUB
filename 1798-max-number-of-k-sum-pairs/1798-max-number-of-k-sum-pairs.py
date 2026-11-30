class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        n = len(nums)
        dic = {}
        cnt = 0
        for i in range(n):
            comp = k - nums[i]

            if dic.get(comp, 0) > 0:
                cnt += 1
                dic[comp] -= 1
            
            else:
                dic[nums[i]] = dic.get(nums[i], 0) + 1

        return cnt