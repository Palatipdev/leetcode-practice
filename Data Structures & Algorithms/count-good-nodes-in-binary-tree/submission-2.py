# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        def traverse(curr,prev):
            if not curr:
                return 0
            newMax = max(curr.val, prev)
            good = 1 if curr.val >= prev else 0

            return good + traverse(curr.left, newMax) + traverse(curr.right, newMax)
        
        return traverse(root,float('-inf'))
        