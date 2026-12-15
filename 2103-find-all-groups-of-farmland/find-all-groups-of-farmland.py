
class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:

        m = len(land)
        n = len(land[0])

        result = []

        for i in range(m):
            for j in range(n):

                if land[i][j] == 1:

                    # Check if this is the top-left corner
                    if (i == 0 or land[i - 1][j] == 0) and \
                       (j == 0 or land[i][j - 1] == 0):

                        # Find bottom row
                        r = i
                        while r + 1 < m and land[r + 1][j] == 1:
                            r += 1

                        # Find rightmost column
                        c = j
                        while c + 1 < n and land[i][c + 1] == 1:
                            c += 1

                        result.append([i, j, r, c])

        return result
