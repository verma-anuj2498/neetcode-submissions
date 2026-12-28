class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        start = 1
        end = min_k = max(piles)

        while start<=end:
            mid = (start+end)//2
            # print(f'mid: {mid}')
            t = 0
            for pile in piles:
                # print(f'pile: {pile}, time = {-(-pile//mid)}')
                t += -(-pile//mid)
            # print(f'total time: {t}')
            if t > h:
                # print('moving right')
                start = mid + 1
            else:
                # print('moving left')
                end = mid - 1
                min_k = min(min_k, mid)
            # print('*'*15)
        
        # print(f'min: {min_k}')
        return min_k
        