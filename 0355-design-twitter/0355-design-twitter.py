import heapq
class Twitter:
    def __init__(self):
        self.timestamp = 0
        self.usermap = {}
        self.tweetmap = {}

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.timestamp+=1
        if userId not in self.tweetmap:
            self.tweetmap[userId] = []
        self.tweetmap[userId].append([self.timestamp,tweetId])
    def getNewsFeed(self, userId: int) -> list[int]:
        pq = []
        if userId in self.tweetmap:
            for time,tweetId in self.tweetmap[userId]:
                heapq.heappush(pq,(-time,tweetId))
        if userId in self.usermap:
            for following in self.usermap[userId]:
                if following in self.tweetmap:
                    for time,tweetId in self.tweetmap[following]:
                        heapq.heappush(pq,(-time,tweetId))
        ans = []
        while(pq and len(ans)<10):
            _,tweetId = heapq.heappop(pq)
            ans.append(tweetId)
        return ans
    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.usermap:
            self.usermap[followerId] = set()
        self.usermap[followerId].add(followeeId)
    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.usermap:
            return 
        self.usermap[followerId].remove(followeeId)

# Your Twitter object will be instantiated and called as such:
# obj = Twitter()
# obj.postTweet(userId,tweetId)
# param_2 = obj.getNewsFeed(userId)
# obj.follow(followerId,followeeId)
# obj.unfollow(followerId,followeeId)