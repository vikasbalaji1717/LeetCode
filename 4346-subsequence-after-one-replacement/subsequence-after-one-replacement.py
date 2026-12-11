
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m = len(s)
        n = len(t)

        if m > n:
            return False

        # Find earliest positions for matching prefixes
        left = [n] * m
        j = 0

        for i in range(m):
            while j < n and t[j] != s[i]:
                j += 1

            if j == n:
                break

            left[i] = j
            j += 1

        # Find latest positions for matching suffixes
        right = [-1] * m
        j = n - 1

        for i in range(m - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1

            if j < 0:
                break

            right[i] = j
            j -= 1

        # Try replacing each character of s
        for i in range(m):
            prefix_end = -1 if i == 0 else left[i - 1]
            suffix_start = n if i == m - 1 else right[i + 1]

            if prefix_end + 1 < suffix_start:
                return True

        return False
