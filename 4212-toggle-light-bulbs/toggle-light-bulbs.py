
class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        arr = [False] * 101

        for bulb in bulbs:
            arr[bulb] = not arr[bulb]

        result = []

        for i in range(1, 101):
            if arr[i]:
                result.append(i)

        return result
