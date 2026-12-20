
class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)

        # Calculate sum of subarray maximums
        def sumMax():
            prev = [-1] * n
            nxt = [n] * n
            stack = []

            # Previous strictly greater
            for i in range(n):
                while stack and nums[stack[-1]] <= nums[i]:
                    stack.pop()

                if stack:
                    prev[i] = stack[-1]

                stack.append(i)

            stack = []

            # Next greater or equal
            for i in range(n - 1, -1, -1):
                while stack and nums[stack[-1]] < nums[i]:
                    stack.pop()

                if stack:
                    nxt[i] = stack[-1]

                stack.append(i)

            total = 0

            for i in range(n):
                total += nums[i] * (i - prev[i]) * (nxt[i] - i)

            return total

        # Calculate sum of subarray minimums
        def sumMin():
            prev = [-1] * n
            nxt = [n] * n
            stack = []

            # Previous strictly smaller
            for i in range(n):
                while stack and nums[stack[-1]] >= nums[i]:
                    stack.pop()

                if stack:
                    prev[i] = stack[-1]

                stack.append(i)

            stack = []

            # Next smaller or equal
            for i in range(n - 1, -1, -1):
                while stack and nums[stack[-1]] > nums[i]:
                    stack.pop()

                if stack:
                    nxt[i] = stack[-1]

                stack.append(i)

            total = 0

            for i in range(n):
                total += nums[i] * (i - prev[i]) * (nxt[i] - i)

            return total

        return sumMax() - sumMin()
