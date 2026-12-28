class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if s == t:
            return s
        size_s = len(s)
        size_t = len(t)
        need_map = {}

        for i in range(size_t):
            need_map[t[i]] = 1+need_map.get(t[i],0)
        
        have_map = {key:0 for key in need_map.keys()}
        have = 0
        need = sum(need_map.values())
        # print(f"need_map: {need_map}, have_map: {have_map}, have: {have}, need: {need}")
        l = 0
        r = 0
        res = size_s
        ans = ''
        # for i in range(size_s):
        #     if have < need:
        #         print(s[r], s[r] in t)
        #         if s[r] in t:
        #             have_map[s[r]] += 1
        #             have += 1
        #         elif have == 0:
        #             l +=1
        #         r += 1
        #     print('r: ', r, 'i:', i)
        #     if have == need:
        #         r -= 1
        #         print(i, 'got one', l, r)
        #         if r-l+1<res:
        #             res = r-l+1
        #             ans = s[l:r+1]
        #             print('possible outcome: ', ans, l, r)
        #         print(f'l: {l}, r: {r}, sl in t?: {s[l] in t}')
        #         if s[l] in t:
        #             have_map[s[l]] -= 1
        #             have -= 1
        #             l += 1
        #             r += 1
        #             print(f'havemap: {have_map}, have: {have}, l: {l}')

        while r < size_s:
            # print('r: ', r)
            if s[r] in t:
                # print('s[r] in t', s[r] in t)
                have_map[s[r]] += 1
                # print('have_map for s[r] increased: ', have_map[s[r]], s[r])
                if have_map[s[r]] <= need_map[s[r]]:
                    have += 1
                    # print('have val incremented: ', have)
            
            while have == need:
                # print('have == need', r-l+1 < res, r, l, r-l+1, res)
                if r-l+1 <= res:
                    res = r-l+1
                    ans = s[l:r+1]
                    # print(f'possible answer: {ans}')
                if s[l] in t:
                    have_map[s[l]] = max(have_map[s[l]] - 1, 0)
                    if have_map[s[l]] < need_map[s[l]]:
                        have -= 1
                l += 1
            r += 1
                
        print(ans)
        return ans