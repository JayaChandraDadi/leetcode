class Solution:
    def minOperations(self, target: list[int], arr: list[int]) -> int:
        hashmap = {}
        for i in range(len(target)):
            hashmap[target[i]] = i
        indices = []
        for i in range(len(arr)):
            if arr[i] in hashmap:
                indices.append(hashmap[arr[i]])
        n = len(indices)
        ans = []
        for num in indices:
            if not ans or ans[-1]<num:
                ans.append(num)
            else:
                low = 0
                high = len(ans)
                while(low<=high):
                    mid = (low + high)//2
                    if ans[mid]>=num:
                        res_idx = mid
                        high = mid - 1
                    else:
                        low = mid + 1
                ans[res_idx] = num
        return len(target) - len(ans)