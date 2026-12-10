class Solution(object):
    def findMiddleIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        for i in range(len(nums)):
            n = nums[:i]
            m = nums[i+1::]
            x = sum(n)
            y = sum(m)
            if x == y:
                return i
                break
        return -1

        
        