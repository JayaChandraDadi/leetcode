class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        n = len(nums)
        hashmap = {}
        sum1 = 0
        ans = float('-inf')
        for i in range(n):
            if nums[i] not in hashmap:
                hashmap[nums[i]] = sum1
            else:
                hashmap[nums[i]] = min(hashmap[nums[i]],sum1)
            sum1+=nums[i]
            if nums[i] - k in hashmap:
                ans = max(ans,sum1 - hashmap[nums[i] - k])
            if nums[i] + k in hashmap:
                ans = max(ans,sum1 - hashmap[nums[i] + k])
        return ans if ans!=float('-inf') else 0