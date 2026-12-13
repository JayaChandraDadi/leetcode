import heapq
class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        points = set(tuple(x) for x in points)
        pq = []
        heapq.heappush(pq,(0,next(iter(points))))
        ans = 0
        while(pq):
            dist,coordinate = heapq.heappop(pq)
            if coordinate not in points:
                continue
            ans+=dist
            points.remove(coordinate)
            for nei in points:
                new_dist = abs(coordinate[0] - nei[0]) + abs(coordinate[1] - nei[1])
                heapq.heappush(pq,(new_dist,nei))
        return ans