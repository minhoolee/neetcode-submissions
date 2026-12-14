class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # p = [4, 1, 0, 7]
        # s = [2, 2, 1, 1]
        # p1= [6, 3, 1, 8]
        # p2= [8, 5, 2, 9]
        # p3= [10, 7, 3, 10]

        # Brute force solution is loop until all reach target and count each iteration
        # where any car reaches target
        # T: O(target * n)
        # S: O(n)

        # Sort cars by distance
        # Car can catch up to cars to right of it if the time to target <= cars right of it
        # Use monotonic stack
        # Catch up if top of stack <= next
        # p = [0, 1, 4, 5]
        # s = [1, 2, 2, 1]
        # target = 10
        # t = [10, 4.5, 3, 5]
        # stack = [10, 5]
        # count = len(stack)

        # p = [1, 4]
        # s = [3, 2]
        # target = 10
        # t = [3, 3]
        # stack = [3]

        # p = [0, 1, 4, 7]
        # s = [1, 2, 2, 1]
        # target = 10
        # t = [10, 4.5, 3, 3]
        # stack = [10, 4.5, 3]

        position, speed = zip(*sorted(zip(position, speed)))
        time = [(target - p) / s for p, s in zip(position, speed)]
        stack = []

        for i, t in enumerate(time):
            while stack and stack[-1] <= t:
                stack.pop(-1)
            stack.append(t)
        return len(stack)