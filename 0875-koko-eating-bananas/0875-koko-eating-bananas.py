class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        left, right = 1, max(piles) 
        while left <= right:
            hours = 0
            mid = (left + right) // 2
            for pile in piles:
                hours += -(-pile // mid)
            if hours <= h:
                right = mid - 1
            else:
                left = mid + 1
        return left