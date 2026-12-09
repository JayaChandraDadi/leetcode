class Solution:
    def dfs(self,node,src,parent,visited,adj):
        visited[node] = True
        for nei in adj[node]:
            if visited[nei]==True and nei!=src:
                if self.cycle_start==-1:
                    self.cycle_start = nei
                parent[nei] = node
                return True
            elif visited[nei]==True and nei==src:
                continue
            else:
                parent[nei] = node
                if self.dfs(nei,node,parent,visited,adj):
                    return True
        return False
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        n = len(edges)
        parent = [i for i in range(n+1)]
        visited = [False]*(n+1)
        self.cycle_start = -1
        adj = [[]*(n+1) for _ in range(n+1)]
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        self.dfs(1,-1,parent,visited,adj)
        node = self.cycle_start
        cycle = set()
        while(True):
            cycle.add(node)
            node = parent[node]
            if node in cycle:
                break
        for i in range(n-1,-1,-1):
            u = edges[i][0]
            v = edges[i][1]
            if u in cycle and v in cycle:
                return [u,v]

