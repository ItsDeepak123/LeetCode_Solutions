from collections import deque
class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        group_graph = [[] for _ in range(m)]
        item_graph = [[] for _ in range(n)]

        group_indegree = [0] * m
        item_indegree = [0] * n

        for i in range(n):
            for j in beforeItems[i]:
                if group[i] == group[j]:
                    item_graph[j].append(i)
                    item_indegree[i] += 1
                else:
                    group_graph[group[j]].append(group[i])
                    group_indegree[group[i]] += 1

        def topo(graph, indegree):
            q = deque(i for i in range(len(indegree)) if indegree[i] == 0)
            result = []

            while q:
                u = q.popleft()
                result.append(u)

                for v in graph[u]:
                    indegree[v] -= 1
                    if indegree[v] == 0:
                        q.append(v)

            return result if len(result) == len(indegree) else []

        group_order = topo(group_graph, group_indegree)
        item_order = topo(item_graph, item_indegree)

        if not group_order or not item_order:
            return []

        groups = [[] for _ in range(m)]

        for item in item_order:
            groups[group[item]].append(item)

        result = []

        for g in group_order:
            result.extend(groups[g])
        return result   