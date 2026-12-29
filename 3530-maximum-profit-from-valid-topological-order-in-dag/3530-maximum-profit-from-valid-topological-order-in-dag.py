class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        pre = [0] * n

        for u, v in edges:
            pre[v] |= (1 << u)

        total = 1 << n

        dp = [-1] * total
        dp[0] = 0

        for mask in range(total):
            if dp[mask] == -1:
                continue

            pos = mask.bit_count() + 1

            for v in range(n):
                if mask & (1 << v):
                    continue

                if (mask & pre[v]) == pre[v]:
                    newMask = mask | (1 << v)

                    profit = dp[mask] + score[v] * pos

                    dp[newMask] = max(dp[newMask], profit)

        return dp[total - 1]
