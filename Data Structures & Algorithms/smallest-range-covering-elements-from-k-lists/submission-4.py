import heapq
class Solution:
    def smallestRange(self, nums: List[List[int]]) -> List[int]:
        min_heap = []
        element_index = 0
        current_max = -float('inf')
        list_indices = [0 for _ in range(len(nums))]
        for idx,i in enumerate(nums):
            value = i[element_index]
            current_max = max(current_max,value)
            heapq.heappush(min_heap,(i[element_index],idx))
        width = float('inf')
        while(True):
            value,listidx= heapq.heappop(min_heap)
            list_indices[listidx]+=1
            if current_max - value < width:
                result = [value, current_max]
                width = current_max - value  
            if list_indices[listidx] >= len(nums[listidx]):
                break
            
            new_element = nums[listidx][list_indices[listidx]]
            current_max = max(new_element,current_max)
            heapq.heappush(min_heap,(new_element,listidx))

 
        return result
