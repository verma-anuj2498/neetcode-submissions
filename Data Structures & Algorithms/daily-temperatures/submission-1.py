class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        size = len(temperatures)
        stack = []
        op = [0 * i for i in range(size)]
        # print(op)
        i = 0
        while i in range(size):
            # if len(stack)>0:
            while len(stack)>0 and temperatures[stack[-1]] < temperatures[i]:
                # print('*' * 10)
                # print('before stack: ', stack)
                popped_index = stack.pop()
                print(i)
                # print(f'pop: {[popped_index]}')
                op[popped_index] = i - popped_index 
                # print(f'op[]: {op}')
                # print('after stack: ', stack)

            stack.append(i)
            # print(f'push: [{i}]')
            i+=1
        # print(op)
        return op

        