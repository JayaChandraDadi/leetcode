import heapq
class Solution:
    def getOrder(self, tasks: list[list[int]]) -> list[int]:
        n = len(tasks)
        for i in range(n):
            tasks[i].append(i)
        tasks.sort(key=lambda x:x[0])
        current_time = tasks[0][0]
        i = 0
        pq = []
        ans = []
        while(i<n and current_time>=tasks[i][0]):
            _,processing_time,index = tasks[i]
            heapq.heappush(pq,(processing_time,index))
            i+=1
        while(i<n or pq):
            if pq:
                time,index = heapq.heappop(pq)
                current_time+=time
                ans.append(index)
                while(i<n and current_time>=tasks[i][0]):
                    _,processing_time,index = tasks[i]
                    heapq.heappush(pq,(processing_time,index))
                    i+=1
            else:
                current_time = tasks[i][0]
                while(i<n and current_time>=tasks[i][0]):
                    _,processing_time,index = tasks[i]
                    heapq.heappush(pq,(processing_time,index))
                    i+=1
        return ans