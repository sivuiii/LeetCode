class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        slow, n = 0, len(nums)
        for fast in range(n):
            if nums[slow] != nums[fast]:
                slow += 1
                nums[slow] = nums[fast]
        return slow + 1