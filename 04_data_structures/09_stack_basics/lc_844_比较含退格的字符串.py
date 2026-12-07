# 844. 比较含退格的字符串
"""
给定 s 和 t 两个字符串，当它们分别被输入到空白的文本编辑器后，如果两者相等，返回 true 。# 代表退格字符。

注意：如果对空文本输入退格字符，文本继续为空。
【解题思路】
1. stack，判断是否为# 是否为空 退格
"""

from typing import *
from collections import *
from functools import *
from itertools import *
from math import *
import bisect
import heapq


class Solution(object):
    def backspaceCompare(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        stack1 = []
        stack2 = []
        for i in s:
            if stack1 and i == "#":
                stack1.pop()
            else:
                stack1.append(i)
        for i in t:
            if stack2 and i == "#":
                stack2.pop()
            else:
                stack2.append(i)
        return stack1 == stack2


# 快速测试验证
if __name__ == "__main__":
    solution = Solution()
    print(solution.backspaceCompare(s="ab#c", t="ad#c"))
    print(solution.backspaceCompare(s="ab##", t="c#d#"))
    print(solution.backspaceCompare(s="a#c", t="b"))
