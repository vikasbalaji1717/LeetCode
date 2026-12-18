
class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        # Build prefix sums
        P = [0] * (n + 1)
        C = [0] * (n + 1)

        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            C[i + 1] = C[i] + cost[i]

        # DP
        dp = [float('inf')] * (n + 1)
        dp[0] = 0

        total_cost = C[n]

        for i in range(1, n + 1):
            for j in range(i):
                current = (
                    dp[j]
                    + k * total_cost
                    + (P[j] - P[i] - k) * C[j]
                )

                dp[i] = min(dp[i], current)

        return dp[n] + P[n] * C[n]
