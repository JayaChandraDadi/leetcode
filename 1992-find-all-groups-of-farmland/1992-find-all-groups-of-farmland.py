from collections import deque
class Solution:
    def findFarmland(self, grid: list[list[int]]) -> list[list[int]]:
        m = len(grid)
        n = len(grid[0]) if m else 0
        ans = []
        for i in range(m):
            for j in range(n):
                if grid[i][j]==1:
                    r1 = i
                    c1 = j
                    r2 = i
                    c2 = j
                    ans.append([r1,c1])
                    while(r2+1<m and grid[r2+1][c2]==1):
                        r2+=1
                    while(c2+1<n and grid[r2][c2+1]==1):
                        c2+=1
                    ans[-1].append(r2)
                    ans[-1].append(c2)
                    for k in range(r1,r2+1):
                        for l in range(c1,c2+1):
                            grid[k][l] = 0
        return ans
