class Solution:
    def rob(self, nums: List[int]) -> int:
        # no negatives
        # basecase = nums[i] to start
        # F[i] = max(F[i-1], F[i-2] + nums[i])

        #O(1)
        if len(nums) == 1:
            return nums[0]

        #O(1) space
        currMax = max(nums[0], nums[1])
        validPrev = nums[0]

        #O(1)
        if len(nums) == 2:
            return currMax
        
        #O(n)
        for i in range(2,len(nums)):
            prevVal = validPrev
            validPrev = currMax 
            currMax = max(currMax, prevVal + nums[i])
            
        
        return currMax