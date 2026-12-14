import heapq
class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        pq = []
        stop_arr = [float('inf')]*n
        heapq.heappush(pq,(0,0,src))
        adj = [[] for _ in range(n)]
        for u,v,weight in flights:
            adj[u].append([v,weight])
        while(pq):
            cost,stops,node = heapq.heappop(pq)
            if stops>stop_arr[node] or stops>k+1:
                continue
            stop_arr[node] = stops
            if node==dst:
                return cost
            for nei,weight in adj[node]:
                new_cost = cost + weight
                heapq.heappush(pq,(new_cost,stops+1,nei))
        return -1