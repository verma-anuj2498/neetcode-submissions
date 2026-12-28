class TimeMap:

    def __init__(self):
        self.data = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.data:
            self.data[key].append([value, timestamp])
        else:
            self.data[key] = [[value, timestamp]]
        # self.data.append({
        #     key: [[value: timestamp]]
        # })
        

    def get(self, key: str, timestamp: int) -> str:
        lst = self.data.get(key, [])

        l = 0
        r = len(lst) - 1
        res = ''
        while l <= r:
            m = (l+r) // 2
            # print('lst: ', lst)
            ts = lst[m][-1]
            # print('ts', ts, timestamp)
            # if ts == timestamp:
            #     print(f'returnign {lst[m][0]}')
            #     return lst[m][0]

            if ts <= timestamp:
                l = m + 1
                res = lst[m][0]
            else:
                r = m - 1
        # print(f'final l {l}, r {r}, res = {res}')
        return res
            