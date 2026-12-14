# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # 1 -> 2 -> 4
        # 1 -> 3 -> 5
        # 3 -> 6
        # None
        # None
        # None
        # dummy -> 1 -> 1 -> 2 -> 3 -> 3 -> 4 -> 5 -> 6
        # T: O(kn), n = # of all nodes, k = len(lists)
        # S: O(1)
        if len(lists) == 0:
            return None
        dummy = curr = ListNode()
        while not all(node is None for node in lists):
            min_i = 0
            min_node = None
            for i, node in enumerate(lists):
                if not min_node or (node is not None and node.val < min_node.val):
                    min_node = node
                    min_i = i
            curr.next = min_node
            curr = curr.next
            min_node = min_node.next
            lists[min_i] = min_node
        return dummy.next