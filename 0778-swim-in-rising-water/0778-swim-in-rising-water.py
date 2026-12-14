import heapq
class Solution:
    def swimInWater(self, grid: list[list[int]]) -> int:
        n = len(grid)
        pq = []
        visited = [[False]*n for _ in range(n)]
        heapq.heappush(pq,(grid[0][0],0,0))
        drc = [[-1,0],[1,0],[0,-1],[0,1]]
        ans = 0
        visited[0][0] = True
        while(pq):
            t,r,c = heapq.heappop(pq)
            ans = max(t,ans)
            if r==n-1 and c==n-1:
                return ans
            for dr,dc in drc:
                nr = r + dr
                nc = c + dc
                if nr>=0 and nr<n and nc>=0 and nc<n and visited[nr][nc]==False:
                    heapq.heappush(pq,(grid[nr][nc],nr,nc))
                    visited[nr][nc] = True
        return ans