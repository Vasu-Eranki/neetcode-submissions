import heapq
class Solution:

    def smallestRange(self, nums: List[List[int]]) -> List[int]:
        n = len(nums)
        listindices = [0]*n
        min_heap = []
        current_max = -float('inf')
        for idx,i in enumerate(nums):
            value = i[0]
            current_max = max(current_max,value)
            heapq.heappush(min_heap,(value,idx))
        width = float('inf')
        result = [-float('inf'),float('inf')]
        while True:
            number,listidx = heapq.heappop(min_heap)
            listindices[listidx]+=1
            if current_max-number<width:
                width = current_max-number 
                result = [number,current_max]
            if listindices[listidx]>=len(nums[listidx]):
                break
            new_value = nums[listidx][listindices[listidx]]
            current_max = max(current_max,new_value)
            heapq.heappush(min_heap,(new_value,listidx))
        return result