class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # DFS with adjacency list
        # T: O(V + E)
        # S: O(V + E)
        # 0: 1
        # 1: 0, 2, 3, 4
        # 2: 1, 3
        # 3: 1, 2
        # 4: 1
        # visited: 0, 1, 2, 3

        # 0: 1, 2, 3
        # 1: 0, 4
        # 2: 0
        # 3: 0
        # 4: 1
        # visited: 0, 1, 4, 2, 3

        # Create adjacency list
        neighbors = defaultdict(list)
        for u, v in edges:
            neighbors[u].append(v)
            neighbors[v].append(u)
        
        # Do DFS
        visited = set()
        def dfs(u, prev):
            if u in visited:
                return False
            visited.add(u)
            for v in neighbors[u]:
                if v == prev:
                    continue
                if not dfs(v, u):
                    return False
            return True
        
        return dfs(0, -1) and len(visited) == n
