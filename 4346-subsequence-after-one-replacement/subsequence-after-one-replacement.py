class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        # pref[i]: last index in t used to match s[0..i-1] (0 <= i <= n), or -1 if impossible
        pref = [-1] * (n + 1)
        t_ptr = 0
        for i in range(n):
            while t_ptr < m and t[t_ptr] != s[i]:
                t_ptr += 1
            if t_ptr == m:
                break
            pref[i + 1] = t_ptr
            t_ptr += 1

        # Already a subsequence with 0 replacements
        if pref[n] != -1:
            return True

        # suf[i]: first index in t used to match s[i..n-1] (0 <= i <= n), or m if impossible
        suf = [m] * (n + 1)
        t_ptr = m - 1
        for i in range(n - 1, -1, -1):
            while t_ptr >= 0 and t[t_ptr] != s[i]:
                t_ptr -= 1
            if t_ptr < 0:
                break
            suf[i] = t_ptr
            t_ptr -= 1

        # Try replacing s[i] with any character matching some index in (pref[i], suf[i + 1])
        for i in range(n):
            left_bound = pref[i]
            right_bound = suf[i + 1]
            # If prefix or suffix is impossible (except empty prefix i==0 or empty suffix i==n-1),
            # left_bound == -1 (for i>0) or right_bound == m (for i<n-1) prevents a match.
            if (i == 0 or left_bound != -1) and (i == n - 1 or right_bound != m):
                if left_bound + 1 < right_bound:
                    return True

        return False