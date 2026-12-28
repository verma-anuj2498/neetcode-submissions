class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        size_s1 = len(s1)
        size_s2 = len(s2)

        l = 0
        r = l + size_s1
        count_s1 = {}

        for i in s1:
            count_s1[i] = 1 + count_s1.get(i, 0)
        # print(count_s1)

        count_ss2 = {}
        while r <= size_s2:
            # print('r: ', r)
            for j in range(l, r):
                # print(j)
                count_ss2[s2[j]] = 1 + count_ss2.get(s2[j],0)
            # print(count_ss2)
            # if r-l+1==size_s1:
            #     l+=1
            if count_s1 == count_ss2:
                return True
            else:
                # print('clearing ss2')
                count_ss2.clear()
                # print('cts2: ', count_ss2)
                l += 1
                r += 1
        return False

        
        