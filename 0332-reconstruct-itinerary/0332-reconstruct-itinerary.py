class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:
        adj = {}
        for arr,dest in tickets:
            if arr not in adj:
                adj[arr] = []
            adj[arr].append(dest)
        for node,_ in adj.items():
            adj[node].sort(reverse=True)
        ans = []
        def dfs(node,adj):
            if node not in adj:
                ans.append(node)
                return 
            while(adj[node]):
                nei = adj[node].pop()
                dfs(nei,adj)
            ans.append(node)
        dfs('JFK',adj)
        return ans[::-1]