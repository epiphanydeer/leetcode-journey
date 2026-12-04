# 523. 连续的子数组和
"""
给你一个整数数组 nums 和一个整数 k ，如果 nums 有一个 好的子数组 返回 true ，否则返回 false：

一个 好的子数组 是：

 长度 至少为 2 ，且

 子数组元素总和为 k 的倍数。

注意：

 子数组 是数组中 连续 的部分。

 如果存在一个整数 n ，令整数 x 符合 x = n * k ，则称 x 是 k 的一个倍数。0 始终 视为 k 的一个倍数。
【解题思路】
1. 余数定理，找余数相等的，并且长度要至少为2，下标差要>=2
2.
"""

from typing import *
from collections import *
from functools import *
from itertools import *
from math import *
import bisect
import heapq


class Solution(object):
    def checkSubarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: bool
        """
        s = [0] * (len(nums) + 1)
        pos = {0: -1}  # s[0]
        for idx, x in enumerate(nums):
            s[idx + 1] = s[idx] + x
            if s[idx + 1] % k in pos:
                if idx - pos[s[idx + 1] % k] >= 2:
                    return True
            else:
                pos[s[idx + 1] % k] = idx
        return False


# 快速测试验证
if __name__ == "__main__":
    solution = Solution()
    print(solution.checkSubarraySum(nums=[23, 2, 4, 6, 7], k=6))
    print(solution.checkSubarraySum(nums=[23, 2, 6, 4, 7], k=6))
    print(solution.checkSubarraySum(nums=[23, 2, 6, 4, 7], k=13))
