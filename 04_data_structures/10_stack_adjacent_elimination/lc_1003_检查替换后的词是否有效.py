# 1003. 检查替换后的词是否有效
"""
给你一个字符串 s ，请你判断它是否 有效 。
字符串 s 有效 需要满足：假设开始有一个空字符串 t = "" ，你可以执行 任意次 下述操作将 t 转换为 s ：

 将字符串 "abc" 插入到 t 中的任意位置。形式上，t 变为 tleft + "abc" + tright，其中 t == tleft + tright 。注意，tleft 和 tright 可能为 空 。

如果字符串 s 有效，则返回 true；否则，返回 false。
【解题思路】
1. 遇到c的时候找-1 -2是否为b a，是就继续，不是就false
2. 如果不提前false，就因为没append c 导致c消失
"""

from typing import *
from collections import *
from functools import *
from itertools import *
from math import *
import bisect
import heapq


class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        stack = []
        for i in s:
            if i == "c":
                if len(stack) >= 2 and (stack[-1] == "b" and stack[-2] == "a"):
                    stack.pop()
                    stack.pop()
                else:
                    return False
            else:
                stack.append(i)
        return len(stack) == 0


# 快速测试验证
if __name__ == "__main__":
    solution = Solution()
    print(solution.isValid(s="aabcbc"))
    print(solution.isValid(s="abcabcababcc"))
    print(solution.isValid(s="abccba"))
