
class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        # Store each number and its index
        position = {}

        for i, num in enumerate(nums):
            position[num] = i

        # Perform all replacement operations
        for old, new in operations:
            index = position[old]

            nums[index] = new

            position[new] = index
            del position[old]

        return nums
