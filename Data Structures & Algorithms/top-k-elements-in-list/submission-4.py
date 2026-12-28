class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frq = {}

        for i in nums:
            frq[i] = 1 + frq.get(i, 0)
        # print('frq: ', frq)
        ans = [[] for i in range(len(nums)+1)]


        for key,v in frq.items():
            # print('key,v: ', key, v)
            ans[v].append(key)
        # print('ans: ', ans)

        res = []

        for i in range(len(ans)-1, 0, -1):
            for n in ans[i]:
                res.append(n)
                if len(res) == k:
                    return res
        #     if v >= k:
        #         ans.append(key)

        # return ans if len(ans) > 0 else nums
