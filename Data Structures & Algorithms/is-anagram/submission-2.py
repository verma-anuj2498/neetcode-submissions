class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ct_s = {}
        ct_t = {}
        for i in s:
            if i in ct_s:
                ct_s[i] += 1
            else:
                ct_s[i] = 1
        for i in t:
            if i in ct_t:
                ct_t[i] += 1
            else:
                ct_t[i] = 1
        return ct_s == ct_t
        # return ''.join(sorted(s)) == ''.join(sorted(t))
        