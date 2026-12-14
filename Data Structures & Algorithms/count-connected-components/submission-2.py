class UnionFind:
    def __init__(self, n):
        self.parent = [i for i in range(n)]
        self.size = [1 for _ in range(n)]

    def find(self, x):
        # Return parent of x, with compression
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        # Union two clusters, set one's parent to the other
        # Return true if performed union, false if already unioned
        p_x = self.find(x)
        p_y = self.find(y)
        if p_x == p_y:
            return False
        
        if self.size[p_x] > self.size[p_y]:
            self.parent[p_y] = p_x
            self.size[p_x] += self.size[p_y]
        else:
            self.parent[p_x] = p_y
            self.size[p_y] += self.size[p_x]
        return True

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # num_c = 2
        # parent: [1, 1, 2, 3, 4]
        # size:   [1, 2, 1, 1, 1]
        # edges: [[0,1],[0,2],[1,2],[2,3],[2,4]]

        uf = UnionFind(n)
        num_components = n

        for u, v in edges:
            if uf.union(u, v):
                num_components -= 1
    
        return num_components