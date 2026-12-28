class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        ss = set()
        l = 0
        size = len(s)
        res = 0
        for r in range(size):
            while s[r] in ss:
                ss.remove(s[l])
                l += 1
            ss.add(s[r])
            res = max(res, r-l+1)
        return res