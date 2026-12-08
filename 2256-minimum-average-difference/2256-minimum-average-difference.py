class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        prefix = [0]*(n+1)
        sum1 = 0
        minindex = n
        minaverage = float('inf')
        for i in range(1,n+1):
            sum1+=nums[i-1]
            prefix[i] = sum1
        for i in range(n):
            if i==n-1:
                average = abs(prefix[i+1]//(i+1))
            else:
                average =abs(prefix[i+1]//(i+1) - (prefix[n] - prefix[i+1])//(n-i-1))
            if average<minaverage:
                minindex = i
                minaverage = average
        return minindex
