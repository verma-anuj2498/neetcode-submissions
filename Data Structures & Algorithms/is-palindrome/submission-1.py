class Solution:
    def isPalindrome(self, s: str) -> bool:
        start = 0
        new_s = ''.join(char for char in s if char.isalnum()).lower()
        print(new_s)
        size = len(new_s)
        end = size-1
        print('size: ', size)

        while start<=end:
            if new_s[start] == new_s[end]:
                print('start: ', start, 'end: ', end)
                start += 1
                end -= 1
            else:
                return False
        return True

        