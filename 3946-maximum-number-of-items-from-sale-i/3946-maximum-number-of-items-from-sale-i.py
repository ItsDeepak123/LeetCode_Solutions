class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        M = 1500

        freq = [0] * (M + 1)

        for f, p in items:
            freq[f] += 1

        dp = [-1] * (budget + 1)
        dp[0] = 0

        min_price = min(p for f, p in items)

        for f, p in items:
            free = 0

            for j in range(f, M + 1, f):
                free += freq[j]

            free -= 1

            value = free + 1

            for cost in range(budget, p - 1, -1):
                if dp[cost - p] != -1:
                    dp[cost] = max(
                        dp[cost],
                        dp[cost - p] + value
                    )

        ans = 0

        for cost in range(budget + 1):
            if dp[cost] != -1:
                extra = (budget - cost) // min_price

                ans = max(ans, dp[cost] + extra)

        return ans