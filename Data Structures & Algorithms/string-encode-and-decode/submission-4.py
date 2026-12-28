class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ''

        for s in strs:
            l = len(s)
            r = f"{l}~#~{s}"
            res+=r
        return res

    def decode(self, s: str) -> List[str]:

        l = len(s)
        ans = []
        strt_indx = 0
        end_indx = 1
        print('decoding', l)

        while end_indx < l:
            if s[strt_indx:end_indx].isdigit():
                if s[end_indx:end_indx+3] == '~#~':
                    dgt = int(s[strt_indx:end_indx])
                    ss = s[end_indx+3:end_indx+3+dgt]
                    ans.append(ss)
                    strt_indx = end_indx + 3 + dgt
                    end_indx = strt_indx + 1
                else:
                    end_indx += 1
        return ans


