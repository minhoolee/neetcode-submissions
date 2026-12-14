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
        def is_cycle(root, visited, parent):
            if root in visited:
                return True

            visited.add(root)

            for neighbor in adj_map[root]:
                if neighbor == parent:
                    continue
                if is_cycle(neighbor, visited, root):
                    return True
            
            return False

        return not is_cycle(0, visited, -1) and len(visited) == n
        