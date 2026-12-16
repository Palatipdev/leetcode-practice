class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        i,j,k = 0,1, len(nums) - 1
        res = []
        while nums[i] <= 0 and i <= len(nums) - 3:
            curr = nums[i] + nums[j] + nums[k]
            if curr == 0:
                res.append([nums[i], nums[j], nums[k]])
                j += 1
                while j < len(nums) - 2 and nums[j] == nums[j-1]:
                    j += 1
                k -= 1
            elif curr > 0:
                k -= 1
            else:
                j += 1
                while j < len(nums) - 2 and nums[j] == nums[j-1]:
                    j += 1
                

            if k <= j:
                i += 1
                while i <= len(nums) - 3 and nums[i-1] == nums[i]:
                    i += 1
                j,k = i + 1, len(nums) - 1

        return res


            
