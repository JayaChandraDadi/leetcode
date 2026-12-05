class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        sum1 = 0
        n = len(nums)
        hashmap = {}
        ans = 0
        for i in range(n):
            sum1+=nums[i]
            remainder = sum1%k
            if remainder==0:
                ans+=1
            if remainder in hashmap:
                ans+=hashmap[remainder]
            if remainder not in hashmap:
                hashmap[remainder] = 0
            hashmap[remainder]+=1
        return ans