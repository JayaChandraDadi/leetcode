import heapq
class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        pq = []
        ans = []
        for x,y in points:
            dist = x**2 + y**2
            if len(pq)<k:
                heapq.heappush(pq,(-dist,[x,y]))
            elif dist<abs(pq[0][0]):
                heapq.heappop(pq)
                heapq.heappush(pq,(-dist,[x,y]))
        for dist,point in pq:
            ans.append(point)
        return ans