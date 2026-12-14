# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.max_path_sum = -sys.maxsize

    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        # DFS post order recursive
        # Find max path in left and right subtrees
        # global_max = max(global_max, node.val + max_left + max_right)
        # Return node.val + max(max_left, max_right) to parent
        # T: O(n)
        # S: O(n)
        if root is None:
            return 0
        
        def dfs(node: Optional[TreeNode]) -> int:
            if node is None: 
                return 0
            max_left = max(dfs(node.left), 0)
            max_right = max(dfs(node.right), 0)
            # Check if path through node is global max
            self.max_path_sum = max(self.max_path_sum, node.val + max_left + max_right)
            # Only return single maximal path through node to parent
            return node.val + max(max_left, max_right)
        
        dfs(root)
        return self.max_path_sum