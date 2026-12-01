import heapq
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        pq = []
        hashmap = {}
        ans = []
        n = len(nums)
        for i in range(n):
            if nums[i] not in hashmap:
                hashmap[nums[i]] = 0
            hashmap[nums[i]]+=1
        for el,ct in hashmap.items():
            heapq.heappush(pq,(ct,el))
            if len(pq)>k:
                heapq.heappop(pq)
        for ct,el in pq:
            ans.append(el)
        return ans
            