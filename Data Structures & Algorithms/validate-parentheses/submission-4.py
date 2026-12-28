class Solution:
    def isValid(self, s: str) -> bool:
        symbols = {
            '(':')',
            '{':'}',
            '[':']'
        }
        st = []

        for i in s:
            # print(f"i: {i}")
            if st and st[-1] in symbols and symbols[st[-1]] == f"{i}":
                    # print(f"st top ele: {st[-1]}")
                    st.pop()
                # else:
                #     return False
            else:
                # print(f'adding {i}')
                st.append(f"{i}")
        
        return len(st)==0


        