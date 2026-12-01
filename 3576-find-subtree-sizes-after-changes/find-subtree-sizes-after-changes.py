from typing import List


class Solution:
    def findSubtreeSizes(self, parent: List[int], s: str) -> List[int]:
        n = len(parent)
        orig_children: List[List[int]] = [[] for _ in range(n)]
        for node in range(1, n):
            orig_children[parent[node]].append(node)

        new_parent = parent[:]
        last_seen = [-1] * 26

        def assign_parents(u: int) -> None:
            idx = ord(s[u]) - ord("a")
            prev_anc = last_seen[idx]
            if prev_anc != -1 and u != 0:
                new_parent[u] = prev_anc

            last_seen[idx] = u
            for v in orig_children[u]:
                assign_parents(v)
            last_seen[idx] = prev_anc

        assign_parents(0)

        final_children: List[List[int]] = [[] for _ in range(n)]
        for node in range(1, n):
            final_children[new_parent[node]].append(node)

        ans = [1] * n

        def compute_sizes(u: int) -> int:
            size = 1
            for v in final_children[u]:
                size += compute_sizes(v)
            ans[u] = size
            return size

        compute_sizes(0)
        return ans