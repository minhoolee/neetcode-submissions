"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:

    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        # DFS, recursively store neighbors, return deep copy
        # Base case: return deep copy of node with val and empty neighbors
        # T: O(n + e)
        # S: O(n + e)

        node_map = {}

        def helper(node_to_copy):
            if node_to_copy is None:
                return None
            node_val = node_to_copy.val
            if node_val in node_map:
                return node_map[node_val]
            new_node = Node(node_val)
            node_map[node_val] = new_node
            new_node.neighbors = [helper(neighbor) for neighbor in node_to_copy.neighbors]
            return new_node
        
        return helper(node)

