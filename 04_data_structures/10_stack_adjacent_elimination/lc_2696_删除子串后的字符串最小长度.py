# 2696. 删除子串后的字符串最小长度
"""
给你一个仅由 大写 英文字符组成的字符串 s 。

你可以对此字符串执行一些操作，在每一步操作中，你可以从 s 中删除 任一个 "AB" 或 "CD" 子字符串。

通过执行操作，删除所有 "AB" 和 "CD" 子串，返回可获得的最终字符串的 最小 可能长度。

注意，删除子串后，重新连接出的字符串可能会产生新的 "AB" 或 "CD" 子串。
【解题思路】
1. 相邻删除用栈
"""

from typing import *
from collections import *
from functools import *
from itertools import *
from math import *
import bisect
import heapq


class Solution(object):
    def minLength(self, s):
        """
        :type s: str
        :rtype: int
        """
        stack = []
        for i in s:
            if stack and (
                stack[-1] == "A" and i == "B" or (stack[-1] == "C" and i == "D")
            ):
                stack.pop()
            else:
                stack.append(i)
        return len(stack)


# 快速测试验证
if __name__ == "__main__":
    solution = Solution()
    print(solution.minLength("ABFCACDB"))
    print(solution.minLength("ACBBD"))


class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for i in s:
            if (
                stack
                and abs(ord(stack[-1]) - ord(i)) == 1
                or abs(ord(stack[-1]) - ord(i) == 25)
            ):
                stack.pop()
            else:
                stack.append(i)
        return stack
