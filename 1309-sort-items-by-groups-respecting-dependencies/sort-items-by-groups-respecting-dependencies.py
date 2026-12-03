from collections import defaultdict, deque


class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        # 1. Give each ungrouped item (-1) its own unique group ID
        next_group = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group
                next_group += 1

        total_groups = next_group

        # 2. Build item graph and group graph
        item_graph = defaultdict(list)
        item_indegree = [0] * n

        group_graph = defaultdict(list)
        group_indegree = [0] * total_groups

        for curr in range(n):
            curr_group = group[curr]
            for prev in beforeItems[curr]:
                # Item dependency: prev -> curr
                item_graph[prev].append(curr)
                item_indegree[curr] += 1

                # Group dependency if in different groups: group[prev] -> group[curr]
                prev_group = group[prev]
                if prev_group != curr_group:
                    group_graph[prev_group].append(curr_group)
                    group_indegree[curr_group] += 1

        def topo_sort(graph: dict[int, list[int]], indegree: list[int], node_count: int) -> list[int]:
            queue = deque([i for i in range(node_count) if indegree[i] == 0])
            order = []
            while queue:
                node = queue.popleft()
                order.append(node)
                for nxt in graph[node]:
                    indegree[nxt] -= 1
                    if indegree[nxt] == 0:
                        queue.append(nxt)
            return order if len(order) == node_count else []

        # 3. Sort groups and items
        group_order = topo_sort(group_graph, group_indegree, total_groups)
        if not group_order:
            return []

        item_order = topo_sort(item_graph, item_indegree, n)
        if not item_order:
            return []

        # 4. Bucket items by their sorted order within each group, then emit by group_order
        grouped_items: dict[int, list[int]] = defaultdict(list)
        for item in item_order:
            grouped_items[group[item]].append(item)

        ans = []
        for g in group_order:
            ans.extend(grouped_items[g])

        return ans