class Solution:
    def isPalindrome(self, s: str) -> bool:

        n = []
        for val in s:
            if val.isalnum():
                n.append(val.lower())

        left, right = 0, len(n) - 1
        while left <= right:
            if n[left] != n[right]:
                return False
            left += 1
            right -= 1

        return True