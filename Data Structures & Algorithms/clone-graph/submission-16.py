"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        nodeMap = {}

        def dfs(node):
            if not node:
                return
            
            newNode = Node(node.val)
            nodeMap[node] = newNode

            for neighbor in node.neighbors:
                if neighbor not in nodeMap:
                    dfs(neighbor)
                newNode.neighbors.append(nodeMap[neighbor])
        
        dfs(node)
        return None if not node else nodeMap[node]