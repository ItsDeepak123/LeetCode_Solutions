class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)

        count = [0] * (n + 1)
        min_price = float('inf')

        for f, p in items:
            count[f] += 1
            min_price = min(min_price, p)

        gain = [0] * (n + 1)

        for i in range(1, n + 1):
            total = 0

            for j in range(i, n + 1, i):
                total += count[j]

            gain[i] = total - 1

        deals = []

        for f, p in items:
            if gain[f] > 0 and p < 2 * min_price:
                deals.append((p, gain[f]))

        deals.sort()

        ans = 0

        for price, capacity in deals:
            buy = min(capacity, budget // price)

            ans += buy * 2
            budget -= buy * price

        ans += budget // min_price

        return ans