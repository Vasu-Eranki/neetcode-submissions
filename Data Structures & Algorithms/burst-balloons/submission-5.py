class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        memo = {}
        def dp(nums):
            if not nums:
                return 0
            if len(nums)==1:
                return nums[0]
            if nums in memo:
                return memo[nums]
            max_return = -float('inf')
            for i in range(len(nums)):
                left,current,right = i-1,i,i+1
                left_side,right_side  = 1,1
                if left>=0:
                    left_side= nums[left]
                if right<len(nums):
                    right_side = nums[right]
                value = left_side*nums[i]*right_side
                total_value = dp(nums[:i]+nums[i+1:])
                max_return =max(max_return,value+total_value)
            memo[nums]=max_return
            return max_return
        max_return= dp(tuple(nums))
        print(memo)
        return dp(tuple(nums))

