# 2848. 与车相交的点
"""
给你一个下标从 0 开始的二维整数数组 nums 表示汽车停放在数轴上的坐标。对于任意下标 i，nums[i] = [starti, endi] ，其中 starti 是第 i 辆车的起点，endi 是第 i 辆车的终点。

返回数轴上被车 任意部分 覆盖的整数点的数目。



示例 1：

输入：nums = [[3,6],[1,5],[4,7]]
输出：7
解释：从 1 到 7 的所有点都至少与一辆车相交，因此答案为 7 。
【解题思路】
1. 若干区间，统一的加减，尝试差分，只在left和right+1进行变化
"""

from typing import *
from collections import *
from functools import *
from itertools import *
from math import *
import bisect
import heapq


class Solution(object):
    def numberOfPoints(self, nums):
        """
        :type nums: List[List[int]]
        :rtype: int
        """
        max_end = max(end for _, end in nums)
        d = [0] * (max_end + 2)
        # 差分
        for start, end in nums:
            d[start] += 1
            d[end + 1] -= 1
        # 求前缀和
        ans, cur = 0, 0
        for i in d:
            cur += i
            if cur > 0:
                ans += 1
        return ans


# 快速测试验证
if __name__ == "__main__":
    solution = Solution()
    print(solution.numberOfPoints(nums=[[3, 6], [1, 5], [4, 7]]))
    print(solution.numberOfPoints(nums=[[1, 3], [5, 7]]))
