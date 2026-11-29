
class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:

        n = len(items)

        # Step 1: Count frequency of each factor
        freq = [0] * (n + 1)

        for factor, price in items:
            freq[factor] += 1

        # Step 2: Calculate the number of divisible items
        gain = [0] * (n + 1)

        for f in range(1, n + 1):
            total = 0

            for multiple in range(f, n + 1, f):
                total += freq[multiple]

            gain[f] = total - 1

        # Step 3: Find the cheapest item price
        min_price = min(price for factor, price in items)

        # Step 4: Collect useful double-value purchases
        options = []

        for factor, price in items:
            if price < 2 * min_price and gain[factor] > 0:
                options.append((price, gain[factor]))

        # Step 5: Buy cheapest double-value purchases first
        options.sort()

        answer = 0

        for price, count in options:

            buy = min(count, budget // price)

            answer += 2 * buy
            budget -= price * buy

        # Step 6: Spend remaining budget on cheapest item
        answer += budget // min_price

        return answer
