from collections import deque
class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        q = deque()
        adj = [[]*numCourses for _ in range(numCourses)]
        indegree = [0]*(numCourses)
        for u,v in prerequisites:
            adj[v].append(u)
            indegree[u]+=1
        for i in range(numCourses):
            if indegree[i]==0:
                q.append(i)
        while(q):
            node = q.popleft()
            for nei in adj[node]:
                indegree[nei]-=1
                if indegree[nei]==0:
                    q.append(nei)
        for i in range(numCourses):
            if indegree[i]!=0:
                return False
        return True
