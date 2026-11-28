import math
class Solution:
    def eatsBananas(self,piles:List[int],eating_rate:int)->int:
        number_of_hours = 0 
        for p in piles:
            number_of_hours+=math.ceil(p/eating_rate)
        return number_of_hours
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)
        while(left<=right):
            mid = left + (right-left)//2
            number_of_hours = self.eatsBananas(piles,mid)
            if number_of_hours<=h:
                right = mid-1
            else:
                left = mid+1
        return left