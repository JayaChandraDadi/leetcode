from collections import deque
class Solution:
    def nearestExit(self, maze: list[list[str]], entrance: list[int]) -> int:
        m = len(maze)
        n = len(maze[0]) if m else 0
        drc = [[-1,0],[0,1],[0,-1],[1,0]]
        q = deque()
        q.append((entrance[0],entrance[1],0))
        maze[entrance[0]][entrance[1]] = 'T'
        while(q):
            r,c,steps = q.popleft()
            if r==0 or r==m-1 or c==0 or c==n-1:
                if r!=entrance[0] or c!=entrance[1]:
                    return steps
            for dr,dc in drc:
                nr = r + dr
                nc = c + dc
                if nr>=0 and nr<m and nc>=0 and nc<n and maze[nr][nc]!='+' and maze[nr][nc]=='.':
                    q.append((nr,nc,steps+1))
                    maze[nr][nc] = 'T'
        return -1