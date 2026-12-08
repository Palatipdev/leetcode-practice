class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        resList = []
        resList.append(1)
        rightProd = 1

        for i in range(1,len(nums)):
            resList.append(resList[-1] * nums[i-1])
        for i in range(len(nums) - 2 , -1 , -1):
            rightProd *= nums[i+1]
            resList[i] = resList[i] * rightProd


        return resList

        # [1,2,4,6]
        # [1,1,2,8]

        # 2 * 6
        # 1 * (4 * 6)
        # 1 * (2 * 4 * 6)