class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        dic = {}
        cnt = 0
        for n in nums:
            comp = k - n

            if dic.get(comp, 0) > 0:
                cnt += 1
                dic[comp] -= 1
            
            else:
                dic[n] = dic.get(n, 0) + 1

        return cnt