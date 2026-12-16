class Solution:
    def frequencySort(self, s: str) -> str:
        d = dict()
        for ch in s:
            d[ch] = d.get(ch, 0)+1
        res = sorted(s, key = lambda x : (-d[x], ord(x)))
        return ''.join(res)