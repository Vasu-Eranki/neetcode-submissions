import heapq
class Solution:

    def smallestRange(self, nums: List[List[int]]) -> List[int]:
        length = len(nums)
        current_max = -float('inf')
        width = float('inf')
        results = [-float('inf'),float('inf')]
        element_index = [0 for i in range(length)]
        min_heap = []
        for i in range(length):
            value = nums[i][0]
            current_max = max(value,current_max)
            heapq.heappush(min_heap,(value,i))
        while(True):
            value,listindex = heapq.heappop(min_heap)
            element_index[listindex]+=1
            if current_max-value<width:
                width = current_max-value
                results = [value,current_max]
            if element_index[listindex]>=len(nums[listindex]):
                break
            new_value = nums[listindex][element_index[listindex]]
            current_max = max(current_max,new_value)
            heapq.heappush(min_heap,(new_value,listindex))

        return results

