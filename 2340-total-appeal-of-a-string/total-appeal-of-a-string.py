
class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26

        current = 0
        total = 0

        for i, ch in enumerate(s):
            index = ord(ch) - ord('a')

            current += i - last[index]

            last[index] = i

            total += current

        return total
