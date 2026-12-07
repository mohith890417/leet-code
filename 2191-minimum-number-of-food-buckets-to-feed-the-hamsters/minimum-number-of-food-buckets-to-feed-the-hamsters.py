class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = 0
        last_bucket = -2  # Index of the most recently placed food bucket

        for i, ch in enumerate(hamsters):
            if ch == 'H':
                # Already fed by a bucket placed at i - 1
                if last_bucket == i - 1:
                    continue

                # Prefer placing on the right so it can also feed index i + 2
                if i + 1 < n and hamsters[i + 1] == '.':
                    last_bucket = i + 1
                    buckets += 1
                # Otherwise place on the left if available
                elif i - 1 >= 0 and hamsters[i - 1] == '.':
                    buckets += 1
                # Neither side has an empty spot
                else:
                    return -1

        return buckets