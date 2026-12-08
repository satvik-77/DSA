class Solution(object):
    def minimumAverageDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        total = sum(nums)
        s = 0
        l = []
        for i in range(len(nums)):
            s += nums[i]
            total -= nums[i]
            av1 = s/(i+1)
            av2 = total
            n = len(nums) - i - 1
            if n == 0:
                av2 = 0
            else:
                av2 /= n
            l.append(abs(av2 - av1))
        m = min(l)
        return l.index(m)

        