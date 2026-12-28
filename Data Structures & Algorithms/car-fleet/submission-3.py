class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        size = len(position)
        pos_speed = {
            position[i]: (target-position[i])/speed[i] for i in range(size)
        }
        st = []
        # print(pos_speed)
        # time = []
        # for i in range(size):
        #     time.append((target-position[i])/pos_speed[position[i]])
        
        sorted_pos_time = dict(sorted(pos_speed.items(), reverse=True))
        # print(sorted_pos_time)
        st = []
        st.append(next(iter(sorted_pos_time.values())))
        for key,val in sorted_pos_time.items():
            if st and val > st[-1]:
                st.append(val)
            else:
                continue
        # print('st: ', st)
        return len(st)

        # print(time)



        # size = len(position)
        # time_array = {}
        # res = []
        # for i in range(size):
        #     rd = target - position[i]
        #     total_time = -(-rd // speed[i])
        #     time_array[position[i]]=total_time
        #     print('tt: ', time_array)

        # time_desc = dict(sorted(time_array.items(), reverse=True))
        # print(time_desc)

        # # ctr = 0
        # res.append(next(iter(time_desc.values())))
        # print('first ele: ',res)
        # for key, val in time_desc.items():
        #     # if val > res[-1]:
        #     #     res.append(val)

        #     if val <= res[-1]:
        #         print('do not add: ', key, val, res[-1])
        #     else:
        #         res.append(val)

        
        # print(res, len(res))



        # return len(res)
        