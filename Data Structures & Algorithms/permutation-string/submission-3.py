class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        size_s1 = len(s1)
        size_s2 = len(s2)

        count_s1 = {}

        for i in s1:
            count_s1[i] = 1 + count_s1.get(i, 0)

        l = 0
        count_ss2 = {}

        for i in range(size_s2):
            count_ss2[s2[i]] = 1 + count_ss2.get(s2[i],0)
            if i-l+1 > size_s1:
                count_ss2[s2[l]] -= 1
                if count_ss2[s2[l]] == 0:
                    del count_ss2[s2[l]]
                l += 1
            
            if i-l+1 == size_s1:
                if count_s1 == count_ss2:
                    return True
        # while r <= size_s2:
        #     for j in range(l, r):
        #         count_ss2[s2[j]] = 1 + count_ss2.get(s2[j],0)
        #     if count_s1 == count_ss2:
        #         return True
        #     else:
        #         count_ss2.clear()
        #         l += 1
        #         r += 1
        return False

        
        