class Solution(object):
    def maxProfit(self, prices):
       min_price=float('inf')
       max_price=0

       for i in prices:
        if i<min_price:
            min_price=i
        profit=i-min_price

        if profit>max_price:
            max_price=profit
       return max_price        