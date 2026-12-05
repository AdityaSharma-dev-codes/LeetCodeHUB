class Solution:
    def removeStars(self, s: str) -> str:
        stack = list(s)
        stars = 0
        
        for i in range(len(s) - 1, -1, -1):
            print(s[i])
            if s[i] == '*':
                stack.pop(i)
                stars += 1
            
            if s[i].isalnum() and stars > 0:
                stack.pop(i)
                stars -= 1
            
            if s[i].isalnum() and stars == 0:
                pass
        
        return "".join(stack)