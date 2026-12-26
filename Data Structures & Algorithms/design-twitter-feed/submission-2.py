class Twitter:
    """
    Tweets have tweetId and userId
    getNewsFeed = tweetIds by user or user following
    Key tweets by userId
    Key followeeId by userId (followerId)

    Naive:
    Two hashmaps + need to order tweets by most recent (stack?). Stack needs to be across all users and skip users not in news feed using hashset

    Let t = # of total tweets, u = # of users
    T: post O(1), get O(ut), follow O(1) unfollow O(1)
    S: O(t + u)

    Scaling on t is poor, ideally scale only on u

    Max heap per query:
    Two hashmaps + monotonic counter on post + per getNewsFeed heap of latest tweets across follower + followees. 

    Let t = # of total tweets, u = # of users, f = # of followees
    T: post O(1), get O(f + 10logf), follow O(1) unfollow O(1)
    S: O(t + u^2)

    Test:
    tweets = {
        1: [(10, 0)]
        2: [(20, 1)]
    }
    followees = {
        1: {2}
    }
    tweetCount = 2
    feed = []
    heap = {
        (0, 10, 1, 0)
    }

    post(1, 10)
    post(2, 20)
    get(1) -> [10]
    follow(1, 2)
    get(1) -> [20, 10]
    """

    def __init__(self):
        self.tweets: Dict[int, List[Tuple[int, int]]] = defaultdict(list)
        self.followees: Dict[int, Set[int]] = defaultdict(set)
        self.tweetCount = 0
        self.FETCH_COUNT = 10

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((tweetId, self.tweetCount))
        self.tweetCount += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        heap = []
        users = self.followees[userId] | {userId}

        # Add latest tweets
        for user in users:
            if len(self.tweets[user]) == 0:
                continue
            tweetIndex = len(self.tweets[user]) - 1
            tweetId, tweetTime = self.tweets[user][tweetIndex]
            heap.append((tweetTime, tweetId, user, tweetIndex))
        heapq.heapify_max(heap)
        
        feed = []
        for _ in range(self.FETCH_COUNT):
            if len(heap) == 0:
                break
            tweetTime, tweetId, user, tweetIndex = heapq.heappop_max(heap)
            feed.append(tweetId)

            # Add the same user's next latest tweet to heap
            if tweetIndex > 0:
                candidateTweetId, candidateTweetTime = self.tweets[user][tweetIndex - 1]
                heapq.heappush_max(heap, (candidateTweetTime, candidateTweetId, user, tweetIndex - 1))
        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followees[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.followees[followerId].discard(followeeId)
