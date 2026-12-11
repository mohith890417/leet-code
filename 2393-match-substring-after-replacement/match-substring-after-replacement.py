from collections import defaultdict


class Solution:

  def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
    n, m = len(s), len(sub)
    if m > n:
      return False

    # allowed[old_char] = set of new_chars that old_char can become
    allowed: dict[str, set[str]] = defaultdict(set)
    for old_ch, new_ch in mappings:
      allowed[old_ch].add(new_ch)

    # Check every starting index i in s for a substring of length m
    for i in range(n - m + 1):
      matched = True
      for j in range(m):
        target_ch = s[i + j]
        orig_ch = sub[j]
        if target_ch != orig_ch and target_ch not in allowed[orig_ch]:
          matched = False
          break
      if matched:
        return True

    return False