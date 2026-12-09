"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        # return a deep copy

        if not node:
            return None
        clone1 = Node(node.val)
        clones = {}
        clones[clone1.val] = clone1

        # clone2 = Node(node.neighbors[0].val)
        # for neighbor in node.neighbors[0].neighbors:
        #     if neighbor.val in clones:
        #         clone2.neighbors.append(clones[neighbor.val]) 
        #     else:
        #         clones[neighbor.val] = Node(neighbor.val)
        #         clone2.neighbors.append(Node(neighbor.val))

        # clones[clone2.val] = clone2

        def clonePopulate(newNode):
            clone = clones[newNode.val]
            for neighbor in newNode.neighbors:
                if neighbor.val in clones:
                    clone.neighbors.append(clones[neighbor.val])
                else:
                    clones[neighbor.val] = Node(neighbor.val)                  
                    clone.neighbors.append(clones[neighbor.val]) 
                    clonePopulate(neighbor)

    
        clonePopulate(node)

        return clone1

