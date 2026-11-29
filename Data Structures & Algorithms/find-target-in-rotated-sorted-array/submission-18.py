class Solution:
    def binarySearch(self,nums:List[int])->int:
        left = 0 
        right = len(nums)-1
        while(left<right):
            mid = left + (right-left)//2
            if nums[mid]<nums[right]:
                right = mid
            else:
                left = mid+1
        return left
    def search(self, nums: List[int], target: int) -> int:
        pivotIdx = self.binarySearch(nums)
        left = 0 
        right = len(nums)-1
        print(pivotIdx)
        if target<=nums[right] and nums[pivotIdx]<=target:
            left = pivotIdx
        else:
            right = pivotIdx-1
        while(left<=right):
            mid = left + (right-left)//2
            if nums[mid]==target:
                return mid
            elif nums[mid]>target:
                right = mid-1
            else:
                left = mid+1
        return -1


        