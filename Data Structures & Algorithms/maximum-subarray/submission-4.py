class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # base case F[1] = nums[0]
        # choice each F[n] = max(F[n-1], F[n]...]
        
        currSum = nums[0]
        res = currSum
        
        for i in range(1,len(nums)):
            currSum = max(currSum + nums[i] , nums[i])
            res = max(res,currSum)

        return res
            