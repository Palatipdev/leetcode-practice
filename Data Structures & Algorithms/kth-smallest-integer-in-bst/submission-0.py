# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # shouldn't go down more than k depth
        visited = []

        def traverse(currRoot):
            if not currRoot:
                return
            traverse(currRoot.left)
            visited.append(currRoot.val)
            traverse(currRoot.right)
        
        traverse(root)
        return visited[k-1]
