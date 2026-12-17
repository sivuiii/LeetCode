class Solution:
    def isPalindrome(self, s: str) -> bool:

        n = []
        for val in s:
            if val.isalnum():
                n.append(val.lower())

        left, right = 0, len(n) - 1
        m = [None] * len(n)

        while left <= right:
            m[left], m[right] = n[right], n[left]
            left += 1
            right -= 1

        return m == n