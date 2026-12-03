class Solution:
    def sortItems(self, n: int, m: int, group: list[int],
                  beforeItems: list[list[int]]) -> list[int]:

        # Give every ungrouped item its own group
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Create graphs
        item_graph = [[] for _ in range(n)]
        group_graph = [[] for _ in range(m)]

        item_indegree = [0] * n
        group_indegree = [0] * m

        # Build dependency graphs
        for i in range(n):
            for prev in beforeItems[i]:

                if group[prev] == group[i]:
                    item_graph[prev].append(i)
                    item_indegree[i] += 1

                else:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        # Topological sorting function
        def topo_sort(graph, indegree):
            queue = []

            for i in range(len(indegree)):
                if indegree[i] == 0:
                    queue.append(i)

            order = []

            while queue:
                node = queue.pop(0)
                order.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            if len(order) == len(indegree):
                return order

            return []

        # Sort items and groups
        item_order = topo_sort(item_graph, item_indegree)
        group_order = topo_sort(group_graph, group_indegree)

        if not item_order or not group_order:
            return []

        # Organize sorted items by group
        grouped_items = [[] for _ in range(m)]

        for item in item_order:
            grouped_items[group[item]].append(item)

        # Combine groups in topological order
        result = []

        for g in group_order:
            result.extend(grouped_items[g])

        return result