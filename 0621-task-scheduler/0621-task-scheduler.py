import heapq
from collections import deque
class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        hashmap = {}
        pq = []
        q = deque()
        maxfreq = float('-inf')
        maxct = 0
        for task in tasks:
            if task not in hashmap:
                hashmap[task] = 0
            hashmap[task]+=1
            maxfreq = max(maxfreq,hashmap[task])
        for task,freq in hashmap.items():
            if freq==maxfreq:
                maxct+=1
            partations = maxfreq - 1
            partation_size = n - (maxct - 1)
            empty_slots = partations*partation_size
            remaining_tasks = len(tasks) - maxfreq*maxct
            idle = max(0,empty_slots - remaining_tasks)
        return len(tasks) + idle