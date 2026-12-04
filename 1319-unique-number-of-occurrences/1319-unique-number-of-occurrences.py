class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        seen = {}
        for i in arr:
            seen[i] = seen.get(i, 0) + 1
        
        if len(set(seen.values())) == len(seen.values()):
            return True
        
        return False