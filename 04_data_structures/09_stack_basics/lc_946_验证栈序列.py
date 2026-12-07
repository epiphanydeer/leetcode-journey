# 946. 验证栈序列
"""
给定 pushed 和 popped 两个序列，每个序列中的 值都不重复，只有当它们可能是在最初空栈上进行的推入 push 和弹出 pop 操作序列的结果时，返回 true；否则，返回 false 。
【解题思路】
1. 用栈的概念，判断栈的-1是否相等来决定操作是否push pop
"""

from typing import *
from collections import *
from functools import *
from itertools import *
from math import *
import bisect
import heapq


class Solution(object):
    def validateStackSequences(self, pushed, popped):
        """
        :type pushed: List[int]
        :type popped: List[int]
        :rtype: bool
        """
        stack = []
        idx = 0
        for i in pushed:
            stack.append(i)
            while stack and stack[-1] == popped[idx]:
                stack.pop()
                idx += 1
        return not stack


# 快速测试验证
if __name__ == "__main__":
    solution = Solution()
    print(
        solution.validateStackSequences(pushed=[1, 2, 3, 4, 5], popped=[4, 5, 3, 2, 1])
    )
    print(
        solution.validateStackSequences(pushed=[1, 2, 3, 4, 5], popped=[4, 3, 5, 1, 2])
    )
