class Solution:
    def solve(self, board: list[list[str]]) -> None:
        m = len(board)
        n = len(board[0]) if m else 0
        visited = [[False]*n for _ in range(m)]
        drc = [[-1,0],[0,1],[0,-1],[1,0]]
        q = deque()
        for i in range(m):
            if board[i][0]=='O':
                q.append((i,0))
                visited[i][0] = True
            if board[i][n-1]=='O':
                q.append((i,n-1))
                visited[i][n-1] = True
        for j in range(n):
            if board[0][j]=='O':
                q.append((0,j))
                visited[0][j] = True
            if board[m-1][j]=='O':
                q.append((m-1,j))
                visited[m-1][j] = True
        while(q):
            r,c = q.popleft()
            for dr,dc in drc:
                nr = r + dr
                nc = c + dc
                if nr>=0 and nr<m and nc>=0 and nc<n and visited[nr][nc]==False and board[nr][nc]=='O':
                    q.append((nr,nc))
                    visited[nr][nc] = True
        for i in range(m):
            for j in range(n):
                if visited[i][j]==False and board[i][j]=='O':
                    board[i][j] = 'X'
            