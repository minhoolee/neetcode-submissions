class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        """
        Two subproblems
        1. Which task can we run right now or do we need to be idle -> queue of runnable times
        2. Of the tasks we can run right, tie break by count remaining -> priority queue

        T: O(n + nlogm), n = # of tasks, m = # of unique tasks
        S: O(n + m)

        For each unique task, push to queue with time 0
        Loop until complete
            Add ready tasks to heap
            Pop highest count task, decrement its count
            Add that task back to queue with time i + n
        When all tasks are count 0 return i

        Test:
        tasks = ["X","X","Y","Y"], n = 2
        unique = [X, Y]
        queue = []
        counts = {
        }
        heap = {
        }
        i = 5

        """
        i = 0
        unique_tasks = list(set(tasks))
        counts: Dict[str, int] = dict(collections.Counter(tasks))
        queue = collections.deque([(task, 0, counts[task]) for task in unique_tasks])
        heap = []

        while queue or heap:
            while len(queue) > 0 and queue[0][1] <= i:
                task, _, count = queue.popleft()
                heapq.heappush_max(heap, (count, task))
            if len(heap) > 0:
                count, task = heapq.heappop_max(heap)
                if count > 1:
                    queue.append((task, i + n + 1, count - 1))  
                i += 1
            elif len(queue) > 0:
                i = max(i, queue[0][1])   
        return i

