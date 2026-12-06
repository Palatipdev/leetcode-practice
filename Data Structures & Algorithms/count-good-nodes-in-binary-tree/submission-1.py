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
            if curr and curr.val >= prev:
                return 1 + traverse(curr.left, max(curr.val, prev)) + traverse(curr.right, max(curr.val, prev))
            else:
                return 0 + traverse(curr.left, max(curr.val, prev)) + traverse(curr.right, max(curr.val, prev))
        
        return traverse(root,float('-inf'))
        