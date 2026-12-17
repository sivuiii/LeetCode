class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        people.sort(reverse = True)
        first, last = 0, len(people) - 1
        boats = 0

        while first <= last:
            if people[first] + people[last] <= limit:
                boats += 1
                last -= 1
                first += 1
            elif people[first] <= limit:
                boats += 1
                first += 1
            else:
                first += 1
        return boats