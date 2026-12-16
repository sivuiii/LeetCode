class Solution:
    def findMin(self, nums: list[int]) -> int:
        left, right = 0, len(nums) - 1
        res = nums[0]

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] <= nums[right]:
                res = min(res, nums[mid])
                right = mid - 1
            else:
                left = mid + 1

        return res