from collections import deque
class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        adj = [[]*numCourses for _ in range(numCourses)]
        indegree = [0]*numCourses 
        ans = []
        q = deque()
        for u,v in prerequisites:
            adj[v].append(u)
            indegree[u]+=1
        for i in range(numCourses):
            if indegree[i]==0:
                q.append(i)
        while(q):
            node = q.popleft()
            ans.append(node)
            for nei in adj[node]:
                indegree[nei]-=1
                if indegree[nei]==0:
                    q.append(nei)
        if len(ans)==numCourses:
            return ans
        return []