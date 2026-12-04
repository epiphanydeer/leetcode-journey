# 560. 和为 K 的子数组
"""
给你一个整数数组 nums 和一个整数 k ，请你统计并返回 该数组中和为 k 的子数组的个数 。

子数组是数组中元素的连续非空序列。
【解题思路】
1. 前缀和，用字典记录历史的前缀和，找到符合的数量关系就是前缀和的差-->连续子数组
"""

from typing import *
from collections import *
from functools import *
from itertools import *
from math import *
import bisect
import heapq


class Solution(object):
    def subarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        d = defaultdict(int)
        ans = 0
        s = [0] * (len(nums) + 1)
        d[s[0]] = 1
        for idx, x in enumerate(nums):
            s[idx + 1] = s[idx] + x
            ans += d[s[idx + 1] - k]
            d[s[idx + 1]] += 1
        return ans


# 快速测试验证
if __name__ == "__main__":
    solution = Solution()
    print(solution.subarraySum(nums=[1, 1, 1], k=2))
    print(solution.subarraySum(nums=[1, 2, 3], k=3))
