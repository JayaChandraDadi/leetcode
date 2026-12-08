from collections import deque
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0]) if m else 0
        q = deque()
        ct = 0
        drc = [[-1,0],[1,0],[0,1],[0,-1]]
        for i in range(m):
            for j in range(n):
                if grid[i][j]==2:
                    q.append((i,j))
        while(q):
            k = len(q)
            for _ in range(k):
                r,c = q.popleft()
                for dr,dc in drc:
                    nr = r + dr
                    nc = c + dc
                    if nr>=0 and nc>=0 and nr<m and nc<n and grid[nr][nc]==1:
                        grid[nr][nc] = 2
                        q.append((nr,nc))
            if q:
                ct+=1
        for i in range(m):
            for j in range(n):
                if grid[i][j]==1:
                    return -1
        return ct