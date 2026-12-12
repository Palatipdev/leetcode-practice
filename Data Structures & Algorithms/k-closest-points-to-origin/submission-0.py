class Solution:
    import math
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        res = []

        for x,y in points:
            res.append([x,y,math.sqrt( ((0-x) * (0-x)) + ((0-y) * (0-y)) )])

        return [[x,y] for x, y, z in sorted(res, key=lambda x : x[2])[:k]]

        