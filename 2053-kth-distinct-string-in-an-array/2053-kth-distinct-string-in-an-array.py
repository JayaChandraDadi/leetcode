class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        n = len(arr)
        buckets = [[] for _ in range(n+1)]
        hashmap = {}
        for i in range(n):
            if arr[i] not in hashmap:
                hashmap[arr[i]] = 0
            hashmap[arr[i]]+=1
        for el,freq in hashmap.items():
            buckets[freq].append(el)
        if len(buckets[1])<k:
            return ""
        return buckets[1][k-1]