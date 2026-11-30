# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        # declaring initial lowerBound and upperBound
        lowerBound  = float('-inf')
        upperBound = float('inf')
        def traverse(root, lowerBound, upperBound):
            if not root:
                return True
            if root.val <= lowerBound or root.val >= upperBound:
                return False
            if root.val > lowerBound and root.val < upperBound:
                return traverse(root.left, lowerBound, root.val) and traverse(root.right, root.val, upperBound)
        
        return traverse(root,lowerBound,upperBound)