class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:

        w1 = {}
        w2 = {}

        for i in word1:
            w1[i] = w1.get(i, 0) + 1

        for i in word2:
            w2[i] = w2.get(i, 0) + 1
        
        return (sorted(w1.values()) == sorted(w2.values()) and w1.keys() == w2.keys())