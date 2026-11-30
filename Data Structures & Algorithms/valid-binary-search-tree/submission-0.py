# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        lowerBound = float('-inf')
        upperBound = float('inf')

        def traverse(currNode: Optional[TreeNode], lowerBound :int, upperBound: int) -> bool:
            if not currNode:
                return True
            if currNode.val <= lowerBound or currNode.val  >= upperBound:
                return False
                # what are exactly the lowerBound and upperBound supposed to be for?
            else:
                return traverse(currNode.left,lowerBound, currNode.val) and traverse(currNode.right, currNode.val, upperBound)       

        return traverse(root, lowerBound, upperBound)
    