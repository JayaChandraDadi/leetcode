class MedianFinder:

    def __init__(self):
        self.length = 0
        self.maxheap = []
        self.minheap = []
    def addNum(self, num: int) -> None:
        self.length+=1
        if self.minheap and num>self.minheap[0]:
            heapq.heappush(self.minheap,(num))
        else:
            heapq.heappush(self.maxheap,(-num))
        if len(self.minheap)>len(self.maxheap):
            el = heapq.heappop(self.minheap)
            heapq.heappush(self.maxheap,(-el))
        if len(self.maxheap)> 1 + len(self.minheap):
            el = -heapq.heappop(self.maxheap)
            heapq.heappush(self.minheap,(el))
    def findMedian(self) -> float:
        if self.length%2==0:
            return (self.minheap[0] - self.maxheap[0])/2
        return -self.maxheap[0]
# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()