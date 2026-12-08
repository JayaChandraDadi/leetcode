class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        m = len(heights)
        n = len(heights[0]) if m else 0
        ans = []
        pacific_visited = [[False]*n for _ in range(m)]
        atlantic_visited = [[False]*n for _ in range(m)]
        drc = [[-1,0],[0,1],[0,-1],[1,0]]
        q = deque()
        for i in range(m):
            pacific_visited[i][0] = True
            q.append((i,0))
        for j in range(n):
            pacific_visited[0][j] = True
            q.append((0,j))
        while(q):
            r,c = q.popleft()
            for dr,dc in drc:
                nr = r + dr
                nc = c + dc
                if nr>=0 and nr<m and nc>=0 and nc<n and pacific_visited[nr][nc]==False and heights[nr][nc]>=heights[r][c]:
                    pacific_visited[nr][nc] = True
                    q.append((nr,nc))
        q = deque()
        for i in range(m):
            atlantic_visited[i][n-1] = True
            q.append((i,n-1))
        for j in range(n):
            atlantic_visited[m-1][j] = True
            q.append((m-1,j))
        while(q):
            r,c = q.popleft()
            for dr,dc in drc:
                nr = r + dr
                nc = c + dc
                if nr>=0 and nr<m and nc>=0 and nc<n and atlantic_visited[nr][nc]==False and heights[nr][nc]>=heights[r][c]:
                    atlantic_visited[nr][nc] = True
                    q.append((nr,nc))
        for i in range(m):
            for j in range(n):
                if atlantic_visited[i][j]==True and pacific_visited[i][j]==True:
                    ans.append([i,j])
        return ans