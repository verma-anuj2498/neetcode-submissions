class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        size = len(temperatures)
        stack = []
        op = [0 * i for i in range(size)]
        i = 0
        while i in range(size):
            while len(stack)>0 and temperatures[stack[-1]] < temperatures[i]:
                popped_index = stack.pop()
                op[popped_index] = i - popped_index 

            stack.append(i)
            i+=1
        return op

        