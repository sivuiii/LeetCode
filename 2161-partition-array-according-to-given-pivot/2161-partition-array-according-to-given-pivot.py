class Solution:
    def pivotArray(self, nums: list[int], pivot: int) -> list[int]:
        low, high, equal = [], [], []
        for val in nums:
            if val < pivot:
                low.append(val)
            elif val > pivot:
                high.append(val)
            else:
                equal.append(val)
        return low + equal + high