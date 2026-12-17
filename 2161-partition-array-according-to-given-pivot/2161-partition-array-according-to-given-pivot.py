class Solution:
    def pivotArray(self, nums: list[int], pivot: int) -> list[int]:
        low, high = [], []
        for val in nums:
            if val < pivot:
                low.append(val)
            elif val > pivot:
                high.append(val)
        for val in nums:
            if val == pivot:
                low.append(val)
        for i in range(len(low)):
            nums[i] = low[i]
        for i in range(len(high)):
            nums[len(low)+i] = high[i]
        return nums