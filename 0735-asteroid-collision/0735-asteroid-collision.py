class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack = []
              
        for a in asteroids:
            alive = True

            if not stack:
                stack.append(a)
                continue
            
            while stack and alive and stack[-1] > 0 and a < 0:
                if abs(a) > stack[-1]:
                    stack.pop()
                elif abs(a) == stack[-1]:
                    stack.pop()
                    alive = False
                else:
                    alive = False
            
            if alive:
                stack.append(a)

        return stack