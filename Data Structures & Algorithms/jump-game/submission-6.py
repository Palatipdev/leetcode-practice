class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # i feel like this is a dp problem
        # base case  = nums[0]
        # choice each time = max(nums[i])

        # maybe greedy?
        # Intervals?
        # Backtracking? after jump backtrack and check the skipped index to see whether that land us at a better possible position to do the next jump

        i = 0
        start = 0
        maxReach = 0
        reachable = [False] * len(nums)
        reachable[0] = True

        while i < len(nums) - 1:

            i += nums[i]
            maxReach = max(maxReach,i)
            if i >= len(nums) - 1:
                return True

            for j in range(start,i + 1):
                reachable[j] = True
            
            if nums[i] == 0:
                found = False
                while start < maxReach:
                    
                    start += 1

                    if nums[start] != 0 and reachable[start]:
                        found = True
                        i = start
                        break

                if not found:
                    return False
            
        return True
            # [1,2,1,0,1]
            # temp = 0 i = 1 j = 0

