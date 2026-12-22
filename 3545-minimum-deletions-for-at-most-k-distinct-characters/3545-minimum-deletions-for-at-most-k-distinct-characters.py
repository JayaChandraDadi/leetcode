class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        hashmap = {}
        n = len(s)
        for i in range(n):
            if s[i] not in hashmap:
                hashmap[s[i]] = 0
            hashmap[s[i]]+=1
        buckets = [[] for _ in range(n+1)]
        for ch,ct in hashmap.items():
            buckets[ct].append(ch)
        ans = 0
        distinct_elements = len(hashmap)
        if distinct_elements<=k:
            return 0
        for i in range(n):
            if not buckets[i]:
                continue
            length = len(buckets[i])
            if distinct_elements - length>=k:
                ans+=(i*length)
                distinct_elements-=length
            else:
                ans+=(i*(distinct_elements - k))
                return ans
        return ans