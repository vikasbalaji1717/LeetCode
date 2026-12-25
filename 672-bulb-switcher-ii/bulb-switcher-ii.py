class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        seen = set()

        for mask in range(16):
            bits = bin(mask).count('1')

            if bits > presses:
                continue

            if (presses - bits) % 2 != 0:
                continue

            state = []

            for i in range(min(n, 6)):
                bulb = 1

                if mask & 1:
                    bulb ^= 1

                if mask & 2 and (i + 1) % 2 == 0:
                    bulb ^= 1

                if mask & 4 and (i + 1) % 2 == 1:
                    bulb ^= 1

                if mask & 8 and (i + 1) % 3 == 1:
                    bulb ^= 1

                state.append(bulb)

            seen.add(tuple(state))

        return len(seen)