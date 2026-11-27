class Solution:
    def reverseVowels(self, s: str) -> str:
        
        v = {'a', 'e', 'i', 'o', 'u', 'A', 'E', 'I' , 'O', 'U'}
        i, j = 0, len(s) - 1
        sl = list(s)
        
        while i < j:
            while i < j and sl[i] not in v:
                i += 1

            while i < j and sl[j] not in v:
                j -= 1

            # Swap s[i] and s[j] 

            sl[i], sl[j] = sl[j], sl[i]

            i += 1
            j -= 1

        return "".join(sl)