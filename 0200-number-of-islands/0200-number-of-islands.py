from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        q = deque()
        m = len(grid)
        n = len(grid[0]) if m else 0
        visited = [[False]*n for _ in range(m)]
        ct = 0
        drc = [(-1,0),(0,1),(0,-1),(1,0)]
        for i in range(m):
            for j in range(n):
                if visited[i][j]==False and grid[i][j]=="1":
                    ct+=1
                    q.append((i,j))
                    visited[i][j] = True
                    while(q):
                        r,c = q.popleft()
                        for dr,dc in drc:
                            nr = r + dr
                            nc  = c + dc
                            if nr>=0 and nc>=0 and nr<m and nc<n and visited[nr][nc]==False and grid[nr][nc]=="1":
                                q.append((nr,nc))
                                visited[nr][nc] = True
        return ct