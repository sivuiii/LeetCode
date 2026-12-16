class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        d = {}
        for key in nums:
            d[key] = d.get(key, 0) + 1
        return sorted(nums, key = lambda x : (d[x], -x))