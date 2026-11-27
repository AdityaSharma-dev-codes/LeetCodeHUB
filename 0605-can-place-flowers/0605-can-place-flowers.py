class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        
        bed = [0] + flowerbed + [0]

        for i in range(1, len(bed) - 1):
            if bed[i] != 0:
                continue
            if bed[i-1] == 0 and bed[i+1] == 0:
                n -= 1
                bed[i] = 1

        if n <= 0:
            return True
        
        return False

        # if len(flowerbed) == 1 and flowerbed[0] == 0:
        #     flowerbed[0] == 1
        #     n -= 1

        # else:
        #     if flowerbed[0] == 0 and flowerbed[1] == 0:
        #         flowerbed[0] = 1
        #         n -= 1

        #     for i in range(1, len(flowerbed) - 1):
        #         if flowerbed[i] == 0:
        #             if flowerbed[i - 1] == 0 and flowerbed[i + 1] == 0:
        #                 flowerbed[i] = 1
        #                 n -= 1
            
        #     if flowerbed[-1] == 0 and flowerbed[-2] == 0:
        #         flowerbed[-1] = 1
        #         n -= 1

        # print(flowerbed, n)
        # if n <= 0:
        #     return True
        
        # return False