class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        valid = []
        nums.sort()
        def recurseList(combination, remaining, k):

            for k in range (k,len(nums)):
                if remaining - nums[k] < 0:
                    return                 
                elif remaining - nums[k] == 0:
                    combination.append(nums[k])
                    valid.append(combination.copy())
                    combination.pop()
                    return
                else:
                    combination.append(nums[k])
                    recurseList(combination, remaining - nums[k],k)
                    combination.pop()
        recurseList([],target,0)

        return valid