class Solution:
    def canTransform(self, start: str, result: str) -> bool:
        if len(start)!=len(result):
            return False
        n = len(start)
        ct1 = 0
        ct2 = 0
        for i in range(n):
            if start[i]=='X':
                ct1+=1
            if result[i]=='X':
                ct2+=1
        if ct1!=ct2:
            return False
        i = 0
        j = 0
        while(i<n and j<n):
            while(i<n and start[i]=='X'):
                i+=1
            while(j<n and result[j]=='X'):
                j+=1
            if i==n or j==n:
                return (i==n and j==n)
            if start[i]!=result[j]:
                return False
            if start[i]=='L' and i<j:
                return False
            if start[i]=='R' and i>j:
                return False
            i+=1
            j+=1
        return True