class Solution(object):
    def minimumDifference(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        nums.sort()
        d = max(nums)
        if len(nums) == 1:
            d -= min(nums)
            return d
        l = []
        for i in range(len(nums)-k+1):
            n = nums[i+k-1] - nums[i]
            l.append(n)
        return min(l)












        