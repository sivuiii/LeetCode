class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        left , right = max(weights), sum(weights)
        while left <= right:
            mid = (left + right) // 2

            days_needed = 1
            ship = 0
            
            for weight in weights:
                if ship + weight <= mid :
                    ship += weight
                else:
                    days_needed += 1
                    ship = weight
            if days_needed <= days :
                right = mid - 1 
            else:
                left = mid + 1
        return left

