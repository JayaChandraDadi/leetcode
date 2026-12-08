from collections import deque
class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0]) if m else 0
        visited = [[False]*n for _ in range(m)]
        maxarea = 0
        q = deque()
        drc = [[-1,0],[0,1],[1,0],[0,-1]]
        for i in range(m):
            for j in range(n):
                if visited[i][j]==False and grid[i][j]==1:
                    area = 1
                    q.append((i,j))
                    visited[i][j] = True
                    while(q):
                        r,c = q.popleft()
                        for dr,dc in drc:
                            nr = r + dr
                            nc = c + dc 
                            if nr>=0 and nr<m and nc>=0 and nc<n and visited[nr][nc]==False and grid[nr][nc]==1:
                                area+=1
                                visited[nr][nc] = True
                                q.append((nr,nc))
                    maxarea = max(maxarea,area)
        return maxarea