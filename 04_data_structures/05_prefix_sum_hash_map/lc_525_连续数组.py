# 525. 连续数组
"""
给定一个二进制数组 nums , 找到含有相同数量的 0 和 1 的最长连续子数组，并返回该子数组的长度。
【解题思路】
1. 把0看成-1，然后找和为0的最大长度，找相同的数的最大下缀
"""

from typing import *
from collections import *
from functools import *
from itertools import *
from math import *
import bisect
import heapq


class Solution(object):
    def findMaxLength(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        s = [0] * (len(nums) + 1)
        nums = [1 if i else -1 for i in nums]
        pos = {0: -1}
        ans = 0
        for idx, x in enumerate(nums):
            s[idx + 1] = s[idx] + x
            if s[idx + 1] in pos:
                ans = max(ans, idx - pos[s[idx + 1]])
            else:
                pos[s[idx + 1]] = idx
        return ans


# 快速测试验证
if __name__ == "__main__":
    solution = Solution()
    print(solution.findMaxLength(nums=[0, 1]))
    print(solution.findMaxLength(nums=[0, 1, 0]))
    print(solution.findMaxLength(nums=[0, 1, 1, 1, 1, 1, 0, 0, 0]))
