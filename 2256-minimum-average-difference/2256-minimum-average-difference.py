class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        sum1 = sum(nums)
        sum2 = 0
        minaverage = float('inf')
        minindex = n
        for i in range(n):
            sum2+=nums[i]
            if i==n-1:
                average = sum2//(i+1)
            else:
                average = abs((sum2)//(i+1) - (sum1 - sum2)//(n-i-1))
            if average<minaverage:
                minindex = i
                minaverage = average
        return minindex