class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        size_s1 = len(s1)
        size_s2 = len(s2)

        l = 0
        r = l + size_s1
        count_s1 = {}

        for i in s1:
            count_s1[i] = 1 + count_s1.get(i, 0)

        count_ss2 = {}
        while r <= size_s2:
            for j in range(l, r):
                count_ss2[s2[j]] = 1 + count_ss2.get(s2[j],0)
            if count_s1 == count_ss2:
                return True
            else:
                count_ss2.clear()
                l += 1
                r += 1
        return False

        
        