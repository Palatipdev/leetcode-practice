class Solution:
    def rob(self, nums: List[int]) -> int:
        # no negatives
        # basecase = nums[i] to start
        # F[i] = max(F[i-1], F[i-2] + nums[i])

        if len(nums) == 1:
            return nums[0]

        res = nums[0]
        currMax = []
        currMax.append(res)
        

        if len(nums) == 2:
            return max(res,nums[1])
        
        currMax.append(max(currMax[-1], nums[1]))

        for i in range(2,len(nums)):
            print(currMax)
            currRes = max(currMax[-1], currMax[-2] + nums[i])
            currMax.append(currRes)
        
        return currMax[-1]