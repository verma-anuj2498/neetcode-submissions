class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        sym = [
            '+', '-', '*', '/'
        ]
        st = []
        evl = 0
        for t in tokens:
            if t == '+':
                st.append(st.pop() + st.pop())
            elif t == '-':
                s1 = st.pop()
                s2 = st.pop()
                st.append(s2 - s1)
            elif t == '*':
                st.append(st.pop() * st.pop())
            elif t =='/':
                s1 = st.pop()
                s2 = st.pop()
                st.append(int(s2 / s1))
            else:
                st.append(int(t))
            
        print(st[0])
        return st[0]
            