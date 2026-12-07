# 2390. 从字符串中移除星号
"""
给你一个包含若干星号 * 的字符串 s 。

在一步操作中，你可以：

 选中 s 中的一个星号。

 移除星号 左侧 最近的那个 非星号 字符，并移除该星号自身。

返回移除 所有 星号之后的字符串。

【解题思路】
1. 遇到星号就pop，同时还要判断stack是否为空
"""

from typing import *
from collections import *
from functools import *
from itertools import *
from math import *
import bisect
import heapq


class Solution(object):
    def removeStars(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack = []
        for i in s:
            if stack and i == "*":
                stack.pop()
            else:
                stack.append(i)
        return "".join(stack)


# 快速测试验证
if __name__ == "__main__":
    solution = Solution()
    print(solution.removeStars(s="leet**cod*e"))
    print(solution.removeStars(s="erase*****"))
