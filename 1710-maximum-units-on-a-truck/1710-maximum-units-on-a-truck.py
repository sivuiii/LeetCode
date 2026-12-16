class Solution:
    def maximumUnits(self, boxTypes: List[List[int]], truckSize: int) -> int:
        boxTypes.sort(key=lambda x: -x[1])

        total_units = 0

        for boxes, units in boxTypes:
            if truckSize - boxes > 0:
                total_units += boxes * units
                truckSize -= boxes
            else:
                total_units += truckSize * units
                break
            
        return total_units