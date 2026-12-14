class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # DFS on each course, track visited, return False if cycle
        # T: O(V * (V + E))
        # S: O(V)

        # Same as above, keep track of visited and path sets
        # In visited means return True, path means return False
        # T: O(V + E)
        # S: O(V)
        # {
        # 1: [0]
        # 0: [1]
        # }
        # visited: {0, 1}
        # path: {0, 1}
        visited = set()
        prereqs_map = defaultdict(list)
        for courses in prerequisites:
            prereqs_map[courses[1]].append(courses[0])

        def dfs(node, path):
            if node in path:
                return False
            if node in visited:
                return True

            visited.add(node)
            path.add(node)

            for neighbor in prereqs_map[node]:
                if not dfs(neighbor, path):
                    return False
            return True
        
        for course in range(numCourses):
            if not dfs(course, set()):
                return False

        return True
        


