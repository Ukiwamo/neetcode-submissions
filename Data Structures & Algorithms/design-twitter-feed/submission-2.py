from collections import defaultdict
import heapq

class Twitter:

    def __init__(self):
        self.time = 0
        self.tweet = defaultdict(list)
        self.following = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        self.tweet[userId].append((self.time, tweetId))
        

    def getNewsFeed(self, userId: int) -> List[int]:
        #全員の最新のツイートをheapに入れる(マイナスにする)
        #最新を取り、その人の次のツイートを追加する
        #これを10回繰り返す
        heap = []
        users = self.following[userId] | {userId}
        for u in users:
            if self.tweet[u]:
                i = len(self.tweet[u]) - 1
                t, tid = self.tweet[u][i]
                heap.append((-t, tid, u, i))
        heapq.heapify(heap)
        res = []
        while heap and len(res) < 10:
            _, tid, u, i = heapq.heappop(heap)
            res.append(tid)
            if i > 0:
                t, prev_id = self.tweet[u][i -1]
                heapq.heappush(heap, (-t, prev_id, u, i -1))
        return res


    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)
        
