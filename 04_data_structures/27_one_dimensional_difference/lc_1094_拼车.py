# 1094. 拼车
"""
车上最初有 capacity 个空座位。车 只能 向一个方向行驶（也就是说，不允许掉头或改变方向）

给定整数 capacity 和一个数组 trips ,  trips[i] = [numPassengersi, fromi, toi] 表示第 i 次旅行有 numPassengersi 乘客，接他们和放他们的位置分别是 fromi 和 toi 。这些位置是从汽车的初始位置向东的公里数。

乘客在接上新乘客之前会被放下。在路线的每个点，车内乘客总数不得超过 capacity。

当且仅当你可以在所有给定的行程中接送所有乘客时，返回 true，否则请返回 false。
【解题思路】
1. 乘客在接上之前会下，所以不在end+1时候减了
"""

from typing import *
from collections import *
from functools import *
from itertools import *
from math import *
import bisect
import heapq


class Solution(object):
    def carPooling(self, trips, capacity):
        """
        :type trips: List[List[int]]
        :type capacity: int
        :rtype: bool
        """
        maxend = max(end for _, _, end in trips)
        d = [0] * (maxend + 1)

        for passenger, start, end in trips:
            d[start] += passenger
            d[end] -= passenger

        cur = 0
        for x in d:
            cur += x
            if cur > capacity:
                return False
        return True


# 快速测试验证
if __name__ == "__main__":
    solution = Solution()
    print(solution.carPooling(trips=[[2, 1, 5], [3, 3, 7]], capacity=4))
    print(solution.carPooling(trips=[[2, 1, 5], [3, 3, 7]], capacity=5))
