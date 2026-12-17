class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        nums.sort(key = lambda x : x**2)
        for i in range(len(nums)):
            nums[i] = nums[i]**2
        return nums