class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        s = []
        n = len(word1)
        if n < len(word2):
            n = len(word2)
        
        for i in range(n):
            if i < len(word1):
                s.append(word1[i])
            if i < len(word2):
                s.append(word2[i])
                
        st = "".join(s)
        return st
