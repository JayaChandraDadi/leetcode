import heapq
class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        self.pq = []
        self.k = k
        for i in range(len(nums)):
            if len(self.pq)<k:
                heapq.heappush(self.pq,nums[i])
            elif nums[i]>self.pq[0]:
                heapq.heappop(self.pq)
                heapq.heappush(self.pq,nums[i])
    def add(self, val: int) -> int:
        if not self.pq or len(self.pq)<self.k:
            heapq.heappush(self.pq,val)
        elif val>self.pq[0]:
            heapq.heappop(self.pq)
            heapq.heappush(self.pq,val)
        return self.pq[0]
# Your KthLargest object will be instantiated and called as such:
# obj = KthLargest(k, nums)
# param_1 = obj.add(val)