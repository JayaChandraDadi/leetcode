import heapq
class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        pq = []
        for el in nums:
            if len(pq)<k:
                heapq.heappush(pq,el)
            elif pq[0]<el:
                heapq.heappop(pq)
                heapq.heappush(pq,el)
        return pq[0]