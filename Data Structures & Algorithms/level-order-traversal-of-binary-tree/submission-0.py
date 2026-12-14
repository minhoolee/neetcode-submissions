# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        q = deque()
        if root:
            q.append(root)
        leveled_nodes = []
        while q:
            nodes = []
            for _ in range(len(q)):
                node = q.popleft()
                if node:
                    nodes.append(node.val)
                    if node.left:
                        q.append(node.left)
                    if node.right:
                        q.append(node.right)
            leveled_nodes.append(nodes)
        return leveled_nodes
            