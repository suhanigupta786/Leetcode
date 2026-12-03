
from collections import deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:

        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        groupGraph = [[] for i in range(m)]
        itemGraph = [[] for i in range(n)]

        groupIndegree = [0] * m
        itemIndegree = [0] * n

        groupItems = [[] for i in range(m)]

        for i in range(n):
            groupItems[group[i]].append(i)

        for i in range(n):
            for j in beforeItems[i]:

                if group[i] == group[j]:
                    itemGraph[j].append(i)
                    itemIndegree[i] += 1

                else:
                    groupGraph[group[j]].append(group[i])
                    groupIndegree[group[i]] += 1

        def topoSort(graph, indegree, nodes):
            q = deque()

            for node in nodes:
                if indegree[node] == 0:
                    q.append(node)

            order = []

            while q:
                node = q.popleft()
                order.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        q.append(neighbor)

            if len(order) == len(nodes):
                return order

            return []

        groupOrder = topoSort(groupGraph, groupIndegree, list(range(m)))

        if not groupOrder:
            return []

        ans = []

        for g in groupOrder:
            itemOrder = topoSort(itemGraph, itemIndegree, groupItems[g])

            if len(itemOrder) != len(groupItems[g]):
                return []

            ans.extend(itemOrder)

        return ans
