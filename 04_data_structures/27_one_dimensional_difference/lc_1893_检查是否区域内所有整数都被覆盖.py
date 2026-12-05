# 1893. 检查是否区域内所有整数都被覆盖
"""
给你一个二维整数数组 ranges 和两个整数 left 和 right 。每个 ranges[i] = [starti, endi] 表示一个从 starti 到 endi 的 闭区间 。

如果闭区间 [left, right] 内每个整数都被 ranges 中 至少一个 区间覆盖，那么请你返回 true ，否则返回 false 。

已知区间 ranges[i] = [starti, endi] ，如果整数 x 满足 starti i ，那么我们称整数x 被覆盖了。
【解题思路】
1. 若干区间，整体加减，考虑差分
"""

from typing import *
from collections import *
from functools import *
from itertools import *
from math import *
import bisect
import heapq


class Solution(object):
    def isCovered(self, ranges, left, right):
        """
        :type ranges: List[List[int]]
        :type left: int
        :type right: int
        :rtype: bool
        """
        d = [0] * 52

        for start, end in ranges:
            d[start] += 1
            d[end + 1] -= 1
        cur = 0
        for i in range(right + 1):
            cur += d[i]
            if i >= left and cur <= 0:
                return False
        return True


# 快速测试验证
if __name__ == "__main__":
    solution = Solution()
    print(solution.isCovered(ranges=[[1, 2], [3, 4], [5, 6]], left=2, right=5))
    print(solution.isCovered(ranges=[[1, 10], [10, 20]], left=21, right=21))
