
class Solution:
    def lastRemaining(self, n: int) -> int:

        head = 1
        step = 1
        remaining = n
        left = True

        while remaining > 1:

            # Update head
            if left or remaining % 2 == 1:
                head += step

            # Number of elements becomes half
            remaining //= 2

            # Distance between remaining numbers doubles
            step *= 2

            # Change direction
            left = not left

        return head
