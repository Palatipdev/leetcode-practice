class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = [[]]

        for num in nums:
            temp = []
            for subset in result:
                temp.append(subset + [num])
            result += temp
        
        return result