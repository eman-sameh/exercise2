class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        occurances = nums.count(val)
        for o in range(occurances):
            nums.remove(val)
        return len(nums)