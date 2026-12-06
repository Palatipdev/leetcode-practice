# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
    # edge case = what if they are in completely seperate tree. for example 3 and 7 are in very seperate so 5 is the parent since 3 is not a descendant of 8 root = [5,3,8,1,4,7,9,null,2]
    # node can be its own descendant
        curr = root

        while curr:
            if p.val <= curr.val and q.val >= curr.val or p.val >= curr.val and q.val <= curr.val:
                return curr
            elif p.val <= curr.val and q.val <= curr.val:
                curr = curr.left
            else:
                curr = curr.right
        # though does this handle the case that p >= curr.val and q <= curr.val . if so, what to do