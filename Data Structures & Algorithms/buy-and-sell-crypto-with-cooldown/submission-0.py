class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)

        holding = [float("-inf")] * n
        selling = [float("-inf")] * n
        resting = [0] * n

        holding[0] = -prices[0]

        for d in range(1, n):
            holding[d] = max(holding[d - 1], resting[d - 1] - prices[d])
            selling[d] = holding[d - 1] + prices[d]
            resting[d] = max(resting[d - 1], selling[d - 1])

        return max(selling[-1], resting[-1])