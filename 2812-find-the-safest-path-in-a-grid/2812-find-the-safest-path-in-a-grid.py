from collections import deque
import heapq
class Solution:
    def maximumSafenessFactor(self, grid: List[List[int]]) -> int:
        n = len(grid)
        dist = [[float('inf')]*n for _ in range(n)]
        visited = [[False]*n for _ in range(n)]
        pq = []
        drc = [[-1,0],[0,1],[0,-1],[1,0]]
        q = deque()
        for i in range(n):
            for j in range(n):
                if grid[i][j]==1:
                    q.append((i,j))
                    dist[i][j] = 0
        while(q):
            r,c = q.popleft()
            for dr,dc in drc:
                nr = r + dr
                nc = c + dc
                if nr>=0 and nc>=0 and nr<n and nc<n and dist[nr][nc]==float('inf'):
                    dist[nr][nc] = dist[r][c] + 1
                    q.append((nr,nc))
        heapq.heappush(pq,(-dist[0][0],0,0))
        visited[0][0] = True
        while(pq):
            safeness,r,c = heapq.heappop(pq)
            safeness = -safeness
            if r==n-1 and c==n-1:
                return safeness
            for dr,dc in drc:
                nr = r + dr
                nc = c + dc
                if nr>=0 and nr<n and nc>=0 and nc<n and visited[nr][nc]==False:
                    min_safeness = min(safeness,dist[nr][nc])
                    heapq.heappush(pq,(-min_safeness,nr,nc))
                    visited[nr][nc] = True
        