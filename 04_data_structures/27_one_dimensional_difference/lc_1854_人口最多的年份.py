# 1854. 人口最多的年份
"""
给你一个二维整数数组 logs ，其中每个 logs[i] = [birthi, deathi] 表示第 i 个人的出生和死亡年份。

年份 x 的 人口 定义为这一年期间活着的人的数目。第 i 个人被计入年份 x 的人口需要满足：x 在闭区间 [birthi, deathi - 1] 内。注意，人不应当计入他们死亡当年的人口中。

返回 人口最多 且 最早 的年份。
【解题思路】
1. 要返回最早的年份，并且在death-1，end
"""

from typing import *
from collections import *
from functools import *
from itertools import *
from math import *
import bisect
import heapq


class Solution(object):
    def maximumPopulation(self, logs):
        """
        :type logs: List[List[int]]
        :rtype: int
        """
        maxend = max(end for _, end in logs)
        d = [0] * (maxend + 1)

        for start, end in logs:
            d[start] += 1
            d[end] -= 1

        cur, ans = 0, 0
        mx = 0
        for idx, x in enumerate(d):
            cur += x
            if cur > mx:
                mx = cur
                ans = idx
        return ans


# 快速测试验证
if __name__ == "__main__":
    solution = Solution()
    print(solution.maximumPopulation(logs=[[1993, 1999], [2000, 2010]]))
    print(solution.maximumPopulation(logs=[[1950, 1961], [1960, 1971], [1970, 1981]]))
