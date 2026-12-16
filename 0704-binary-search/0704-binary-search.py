class Solution:
    def BinarySearch(self, left, right, nums, target):
        if left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                return self.BinarySearch(left, mid-1, nums, target)
            elif nums[mid] < target:
                return self.BinarySearch(mid + 1, right, nums, target)
        else:
            return -1
    def search(self, nums: list[int], target: int) -> int:
        
        return self.BinarySearch(0, len(nums)-1, nums, target)