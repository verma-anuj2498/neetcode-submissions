class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        size = len(numbers)
        left = 0
        right = size-1

        while left <= right:
            sum = numbers[left] + numbers[right]
            # print(f"{sum}, {numbers[left]}, {numbers[right]}")
            if sum == target:
                return [left+1, right+1]
            else:
                if sum > target:
                    right -= 1
                else:
                    left += 1
                
        

