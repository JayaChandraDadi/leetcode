import heapq
class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        pq = []
        adj = [[] for _ in range(n+1)]
        for u,v,w in times:
            adj[u].append([v,w])
        heapq.heappush(pq,(0,k))
        dist = [float('inf')]*(n+1)
        dist[k] = 0
        dist[0] = 0
        while(pq):
            time,node = heapq.heappop(pq)
            for nei,weight in adj[node]:
                new_time = time + weight
                if new_time<dist[nei]:
                    dist[nei] = new_time
                    heapq.heappush(pq,(new_time,nei))
        return max(dist) if max(dist)!=float('inf') else -1