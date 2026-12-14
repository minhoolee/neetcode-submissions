# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # [1, 2, 3, 4, 5, 7, 6]
        # [2, 3, 4, 1, 5, 6, 7]
        # [2, 3, 4, _ 5, 6, 7]
        # [_, 3, 4, _, 5, 6, 7]
        # [_, 3, 4, _, _, 6, 7]
        # [_, _, 4, _, _, 6, 7]
        # [_, _, _, _, _, 6, 7]

        # global var that iterates through preorder
        # recursive helper that creates node and sets left and right to 
        # helper(l, i - 1) and helper(i + 1, r)
        # i = index[global var]
        # base case none if l > r
        root_i = 0
        inorder_idx = {val: i for i, val in enumerate(inorder)}

        def helper(left, right):
            nonlocal root_i
            if left > right:
                return None

            node_val = preorder[root_i]
            node_i = inorder_idx[node_val]
            root_i += 1

            node = TreeNode(node_val)
            node.left = helper(left, node_i - 1)
            node.right = helper(node_i + 1, right)

            return node
        return helper(0, len(inorder) - 1)

