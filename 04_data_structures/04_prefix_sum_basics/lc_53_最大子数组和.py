# 53. 最大子数组和
"""
给你一个整数数组 nums ，请你找出一个具有最大和的连续子数组（子数组最少包含一个元素），返回其最大和。

子数组 是数组中的一个连续部分。
【解题思路】
1. 前缀和，记录最小和，更新最大差
"""

from typing import *
from collections import *
from functools import *
from itertools import *
from math import *
import bisect
import heapq


class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        ans = -inf
        s = [0] * (len(nums) + 1)
        mins = s[0]
        for idx, x in enumerate(nums):
            s[idx + 1] = s[idx] + x
            ans = max(ans, s[idx + 1] - mins)
            # mins在历史前缀和里找最小的
            mins = min(mins, s[idx + 1])
        return ans


# 快速测试验证
if __name__ == "__main__":
    solution = Solution()
    print(solution.maxSubArray(nums=[-2, 1, -3, 4, -1, 2, 1, -5, 4]))
    print(solution.maxSubArray(nums=[1]))
    print(solution.maxSubArray(nums=[5, 4, -1, 7, 8]))
