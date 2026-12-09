class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        # j = 1
        # l = []
        # for i in range(len(prices)):
        #     n = prices[j::]
        #     if n:
        #         m = max(n)
        #     else:
        #         m = 0
        #     if  m > prices[i]:
        #         l.append(abs(m -prices[i]))
        #     j += 1
        # if l:
        #     return max(l)
        # else:
        #     return 0 
        j = 1  
        m = prices[0]  
        p = 0
        l = []
        for i in range(len(prices)):
            if prices[i] < m:
                m = prices[i]
                
            p = max(p, prices[i] - m)
        return p
