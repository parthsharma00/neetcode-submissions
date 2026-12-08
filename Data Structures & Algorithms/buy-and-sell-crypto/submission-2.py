class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = [prices[0]]
        maxdif = 0
        for i in range(1,len(prices)):
            dif = prices[i] - min(left)
            if dif > maxdif:
                maxdif = dif
            left += [prices[i]]
        if maxdif <= 0:
            return 0
        else:
            return maxdif