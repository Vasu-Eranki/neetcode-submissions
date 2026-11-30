class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        length_of_nums=len(nums)
        prefix= [1]*length_of_nums
        suffix = [1]*length_of_nums
        result = [1]*length_of_nums
        prefix[0]=nums[0]
        suffix[-1]=nums[-1]
        for i in range(1,length_of_nums):
            prefix[i]=nums[i]*prefix[i-1]
        for i in range(length_of_nums-2,-1,-1):
            suffix[i]=nums[i]*suffix[i+1]
        for i in range(0,len(nums)):
            left = (i-1)
            right = (i+1)
            value = 1
            if left>=0:
                value*=prefix[left]
            if right<len(nums):
                value*=suffix[right]
            result[i]=value
            
        return result
        