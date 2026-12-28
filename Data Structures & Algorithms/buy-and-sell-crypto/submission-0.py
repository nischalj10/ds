class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # naive solution would be to consider today a buy and then
        # check every future sell for a max profit
        # that would be O(N**2)

        # profit = sell - buy

        # sort - buy the cheapest, sell the most expensive - as long as the 
        # dates work out

        # two pointers - max at right, min at left. walk until left = right

        left = 0
        right = len(prices) - 1

        min_buy = prices[0]
        max_profit = 0

        for i in range(len(prices)):
            if prices[i] >= min_buy:
                # profitable
                profit = prices[i] - min_buy
                max_profit = max(profit, max_profit)
            else:
                min_buy = min(min_buy, prices[i])
        
        return max_profit
        




        # while(left < right):
        #     if prices[left] < prices[right]:
        #         # profitable 
        #         profit = prices[right] - prices[left]
        #         max_profit = profit if profit > max_profit else max_profit
            
        #     if prices[left+1] < prices[left]:
        #         left += 1
            
        #     if prices[right-1] > prices[right]:
        #         right -= 1



