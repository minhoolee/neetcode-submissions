class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # Tree must not have cycles
        # 0 - 1 - 4
        # 0 - 2
        # 0 - 3
        # Not valid if 0 - 4 or 2 - 4 or 3 - 4
        # DFS + adjacency list map
        # T: O(V + E) = O(n + len(edges))
        # S: O(V) = O(n)
        # 0: [1]
        # 1: [0]
        # 2: [3]
        # 3: [2]
        # v: [0, 1, 2, 3]
        # s: [2, 3]
        # p: {3:2}

        adj_map = defaultdict(list)
        for u, v in edges:
            adj_map[u].append(v)
            adj_map[v].append(u)
        parent = {}
        
        visited = set()
        def is_cycle(root, visited, recursion_stack):
            if root in recursion_stack:
                return True
            if root in visited:
                return False

            visited.add(root)
            recursion_stack.add(root)

            for neighbor in adj_map[root]:
                if neighbor in recursion_stack and parent.get(root, -1) != neighbor:
                    return True
                if neighbor not in visited:
                    parent[neighbor] = root
                    if is_cycle(neighbor, visited, recursion_stack):
                        return True
            
            recursion_stack.remove(root)
            return False
        

        recursion_stack = set()
        if is_cycle(0, visited, recursion_stack):
            return False
        
        for node in range(n):
            if node not in visited:
                return False

        return True
        