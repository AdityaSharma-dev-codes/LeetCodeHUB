class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        v = {'a', 'e', 'i', 'o', 'u'}
        best = 0

        for i in range(k):
            if s[i] in v:
                best += 1

        tot = best

        for i in range(k, len(s)):
            if s[i - k] in v:
                tot -= 1
            if s[i] in v:
                tot += 1
            if tot > best:
                best = tot
        
        return best
