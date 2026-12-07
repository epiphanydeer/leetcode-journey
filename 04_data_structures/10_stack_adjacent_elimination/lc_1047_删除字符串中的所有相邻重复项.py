# 1047. 删除字符串中的所有相邻重复项
"""
给出由小写字母组成的字符串 s，重复项删除操作 会选择两个相邻且相同的字母，并删除它们。

在 s 上反复执行重复项删除操作，直到无法继续删除。

在完成所有重复项删除操作后返回最终的字符串。答案保证唯一。
【解题思路】
1. 这种相邻删除最适合栈，每次append都检测是否重复
"""

from typing import *
from collections import *
from functools import *
from itertools import *
from math import *
import bisect
import heapq


class Solution(object):
    def removeDuplicates(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack = []
        for i in s:
            if stack and stack[-1] == i:
                stack.pop()
            else:
                stack.append(i)
        return "".join(stack)


# 快速测试验证
if __name__ == "__main__":
    solution = Solution()
    print(solution.removeDuplicates("abbaca"))
    print(solution.removeDuplicates(s="azxxzy"))
