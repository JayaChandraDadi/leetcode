class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        hashmap = {}
        n = len(nums)
        for i in range(n):
            hashmap[nums[i]] = i
        for  el,num in operations:
            index = hashmap[el]
            nums[index] = num
            del hashmap[el]
            hashmap[num] = index
        return nums