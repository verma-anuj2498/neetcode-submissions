class TimeMap:

    def __init__(self):
        self.data = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.data:
            self.data[key].append([value, timestamp])
        else:
            self.data[key] = [[value, timestamp]]
        

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.data:
            return ''
        lst = self.data.get(key, [])

        l = 0
        r = len(lst) - 1
        res = ''
        while l <= r:
            m = (l+r) // 2
            ts = lst[m][-1]

            if ts <= timestamp:
                l = m + 1
                res = lst[m][0]
            else:
                r = m - 1

        return res
            