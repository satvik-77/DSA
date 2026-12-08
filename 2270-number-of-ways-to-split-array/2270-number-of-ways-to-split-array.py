class Solution(object):
    def waysToSplitArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        total = 0
        for i in nums:
            total += i
        s = 0
        c = 0
        for i in range(len(nums)-1):
            s += nums[i]
            total -= nums[i] 
            if s >= total:
                c += 1
        return c
        
