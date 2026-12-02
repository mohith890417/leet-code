class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a: int, b: int) -> None:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[rb] = ra

        for a, b in pairs:
            union(a, b)

        indices_by_root: dict[int, list[int]] = {}
        chars_by_root: dict[int, list[str]] = {}

        for i, ch in enumerate(s):
            root = find(i)
            indices_by_root.setdefault(root, []).append(i)
            chars_by_root.setdefault(root, []).append(ch)

        result = list(s)
        for root, idxs in indices_by_root.items():
            chars = sorted(chars_by_root[root])
            for idx, ch in zip(idxs, chars):
                result[idx] = ch

        return "".join(result)