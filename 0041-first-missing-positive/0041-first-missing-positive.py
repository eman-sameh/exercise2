class Solution(object):
    def firstMissingPositive(self, nums):
        if 1 not in nums:
            return 1
        
        smlst_pstve = set(range(max(min(nums), 0), len(nums)+1)) - set(nums) - {0}
        if smlst_pstve :
            return min(smlst_pstve)
        else:
            return max(nums) + 1
        