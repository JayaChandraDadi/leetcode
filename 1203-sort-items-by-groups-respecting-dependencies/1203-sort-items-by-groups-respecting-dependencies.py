class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        item_graph = [[] for _ in range(n)]
        item_indegree = [0]*(n)
        for i in range(n):
            if beforeItems[i]==[]:
                continue
            for prev in beforeItems[i]:
                item_graph[prev].append(i)
                item_indegree[i]+=1
        group_id = m
        for i in range(n):
            if group[i]==-1:
                group[i] = group_id
                group_id+=1
        group_graph = [[] for _ in range(group_id)]
        group_indegree = [0]*(group_id)
        for i in range(len(item_graph)):
            prev = i
            for next in item_graph[prev]:
                if group[prev]!=group[next]:
                    if group[next] not in group_graph[group[prev]]:
                        group_graph[group[prev]].append(group[next])
                        group_indegree[group[next]]+=1
        q = deque()
        for i in range(n):
            if item_indegree[i]==0:
                q.append(i)
        group_item_map = {}
        processed_items = 0
        while(q):
            node = q.popleft()
            processed_items+=1
            for neighbour in item_graph[node]:
                item_indegree[neighbour]-=1
                if item_indegree[neighbour]==0:
                    q.append(neighbour)
            if group[node] not in group_item_map:
                group_item_map[group[node]] = []
            group_item_map[group[node]].append(node)
        if processed_items!=n:
            return []
        q = deque()
        for i in range(group_id):
            if group_indegree[i]==0:
                q.append(i)
        topo = []
        while(q):
            node = q.popleft()
            topo.append(node)
            for neighbour in group_graph[node]:
                group_indegree[neighbour]-=1
                if group_indegree[neighbour]==0:
                    q.append(neighbour)
        if len(topo)!=group_id:
            return []
        ans = []
        for i in range(len(topo)):
            grp = topo[i]
            for elements in group_item_map.get(grp, []):
                ans.append(elements)
        return ans
                