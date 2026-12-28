class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # Calculate existing bulb coverage
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)

                diff[left] += 1
                diff[right + 1] -= 1

        # Build coverage information
        covered = [False] * n
        active = 0

        for i in range(n):
            active += diff[i]
            covered[i] = active > 0

        # Greedy placement
        ans = 0
        i = 0

        while i < n:
            if covered[i]:
                i += 1
            else:
                ans += 1

                # Place new bulb at i + 1, if possible
                bulb_pos = min(i + 1, n - 1)

                # Skip positions illuminated by this bulb
                i = bulb_pos + 2

        return ans