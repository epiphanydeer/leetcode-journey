# 1109. 航班预订统计
"""
这里有 n 个航班，它们分别从 1 到 n 进行编号。

有一份航班预订表 bookings ，表中第 i 条预订记录 bookings[i] = [firsti, lasti, seatsi] 意味着在从 firsti 到 lasti （包含 firsti 和 lasti ）的 每个航班 上预订了 seatsi 个座位。

请你返回一个长度为 n 的数组 answer，里面的元素是每个航班预定的座位总数。
【解题思路】
1. 在连续区间上统一加减，考虑差分
"""

from typing import *
from collections import *
from functools import *
from itertools import *
from math import *
import bisect
import heapq


class Solution(object):
    def corpFlightBookings(self, bookings, n):
        """
        :type bookings: List[List[int]]
        :type n: int
        :rtype: List[int]
        """
        d = [0] * (n + 2)
        for first, last, seat in bookings:
            d[first] += seat
            d[last + 1] -= seat
        cur = 0
        ans = []
        for x in d:
            cur += x
            ans.append(cur)
        return ans[1 : n + 1]


# 快速测试验证
if __name__ == "__main__":
    solution = Solution()
    print(
        solution.corpFlightBookings(bookings=[[1, 2, 10], [2, 3, 20], [2, 5, 25]], n=5)
    )
    print(solution.corpFlightBookings(bookings=[[1, 2, 10], [2, 2, 15]], n=2))
