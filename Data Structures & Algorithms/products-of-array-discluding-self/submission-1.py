class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
    
        # basecase = 0
        
        sumList = []
        sumList.append(nums[0])
        
        reverseSumList = []
        reverseSumList.append(nums[-1])

        resList = []

        for i in range(1,len(nums)):
            sumList.append(sumList[-1] * nums[i])

        for i in range(len(nums) - 2, -1, -1):
            reverseSumList.append(reverseSumList[-1] * nums[i])


        for i in range(0,len(nums)):
            if i == 0:
                #everything excluding the first
                resList.append(reverseSumList[-2])
            elif i == len(nums) - 1:
                #everything excluding the last
                resList.append(sumList[-2])
            else:
                resList.append(sumList[i-1] * reverseSumList[len(nums) -2 - i])
        
        return resList
