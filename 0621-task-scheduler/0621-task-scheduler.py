import heapq
from collections import deque
class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        hashmap = {}
        pq = []
        q = deque()
        for task in tasks:
            if task not in hashmap:
                hashmap[task] = 0
            hashmap[task]+=1
        for task,ct in hashmap.items():
            heapq.heappush(pq,(-ct,task))
        timestamp = 0
        while(pq or q):
            if pq:
                freq,task = heapq.heappop(pq)
                timestamp+=1
                freq = abs(freq)
                freq-=1
                if freq!=0:
                    q.append((freq,timestamp+n,task))
            else:
                while(timestamp<q[0][1]):
                    timestamp+=1
            while q and timestamp>=q[0][1]:
                freq,_,task = q.popleft()
                heapq.heappush(pq,(-freq,task))
        return timestamp