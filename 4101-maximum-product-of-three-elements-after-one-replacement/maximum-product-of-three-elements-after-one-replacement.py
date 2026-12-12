
class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        max1 = 0
        max2 = 0

        for num in nums:
            value = abs(num)

            if value >= max1:
                max2 = max1
                max1 = value
            elif value > max2:
                max2 = value

        return max1 * max2 * 100000
