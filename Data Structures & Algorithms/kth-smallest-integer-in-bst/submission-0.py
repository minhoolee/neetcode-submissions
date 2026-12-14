# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # DFS Iterative inorder 
        # T: O(n)
        # S: O(n)

        # stack: []
        # curr: 5
        # i: 4
        stack = []
        curr = root
        i = 0
        while stack or curr:
            while curr:
                stack.append(curr)
                curr = curr.left
            curr = stack.pop()
            if curr:
                i += 1
                if i == k:
                    return curr.val
            curr = curr.right
        return -1
            

            