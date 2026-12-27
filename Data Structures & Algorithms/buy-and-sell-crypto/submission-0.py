class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        min = float('+inf')
        profit = 0

        for i in range(len(prices)):

            if prices[i] < min:
                min = prices[i]
            
            diff = prices[i] - min

            if diff > profit and diff > 0:
                profit = diff

        return profit



            

            

            
        