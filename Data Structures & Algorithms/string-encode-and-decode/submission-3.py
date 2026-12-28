class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ''

        for s in strs:
            l = len(s)
            r = f"{l}~#~{s}"
            # print('r: ', r)
            res+=r
        # print(res)
        return res

    def decode(self, s: str) -> List[str]:

        l = len(s)
        ans = []
        strt_indx = 0
        end_indx = 1
        print('decoding', l)
        # x = s.split('~#~')

        while end_indx < l:
            if s[strt_indx:end_indx].isdigit():
                if s[end_indx:end_indx+3] == '~#~':
                    dgt = int(s[strt_indx:end_indx])
                    # print('dd: ', end_indx, end_indx+3, dgt)
                    ss = s[end_indx+3:end_indx+3+dgt]
                    # print('ss: ', ss, dgt)
                    ans.append(ss)
                    strt_indx = end_indx + 3 + dgt
                    end_indx = strt_indx + 1
                    # print('n strt ndx & n end indx=',strt_indx, end_indx)
                else:
                    end_indx += 1
            # print('ans: ', ans)




        # while strt_indx <= end_indx:
        #     dgt = 0
        #     # print('si: ', s[strt_indx])
        #     if s[strt_indx:end_indx].isdigit() and s[strt_indx:strt_indx+3] == '~#~':
        #         dgt == int(s[strt_indx:end_indx])
        #         ss = s[strt_indx:strt_indx+dgt]
        #         # print('ss: ', ss)
        #         ans.append(ss)
        #         strt_indx = end_indx
        #     end_indx += 1
            

        # for i in range(len(s)):
        #     # print('si: ', s[i:i+3])
        #     if s[i:i+3] == '~#~' and s[i-1].isdigit():
        #         print('llen: ', s[i-1])
        #         n = int(s[i-1])
        #         strt_indx = i+3
        #         end_indx = strt_indx + n
        #         print(f"strt: {strt_indx}, end: {end_indx}")
        #         ss = s[strt_indx:end_indx]
        #         print('ss: ', ss)
        #         ans.append(ss)
        #         i = i + end_indx
        return ans
        # x = s.split('#')
        # print('x: ',x)

