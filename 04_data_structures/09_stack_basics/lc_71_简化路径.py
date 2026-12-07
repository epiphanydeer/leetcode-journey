# 71. 简化路径
"""
给你一个字符串 path ，表示指向某一文件或目录的 Unix 风格 绝对路径 （以 '/' 开头），请你将其转化为 更加简洁的规范路径。

在 Unix 风格的文件系统中规则如下：

 一个点 '.' 表示当前目录本身。

 此外，两个点 '..' 表示将目录切换到上一级（指向父目录）。

 任意多个连续的斜杠（即，'//' 或 '///'）都被视为单个斜杠 '/'。

 任何其他格式的点（例如，'...' 或 '....'）均被视为有效的文件/目录名称。

返回的 简化路径 必须遵循下述格式：

 始终以斜杠 '/' 开头。

 两个目录名之间必须只有一个斜杠 '/' 。

 最后一个目录名（如果存在）不能 以 '/' 结尾。

 此外，路径仅包含从根目录到目标文件或目录的路径上的目录（即，不含 '.' 或 '..'）。

返回简化后得到的 规范路径 。
【解题思路】
1. 用/切分，会出现空字符串，..及以上返回上一级

"""

from typing import *
from collections import *
from functools import *
from itertools import *
from math import *
import bisect
import heapq


class Solution(object):
    def simplifyPath(self, path):
        """
        :type path: str
        :rtype: str
        """
        stack = []
        for i in path.split("/"):
            if i == "" or i == ".":
                continue
            elif i == "..":
                if stack:
                    stack.pop()
            else:
                stack.append(i)
        return "/" + "/".join(stack)


# 快速测试验证
if __name__ == "__main__":
    solution = Solution()
    print(solution.simplifyPath(path="/home/"))
    print(solution.simplifyPath(path="/home//foo/"))
    print(solution.simplifyPath(path="/home/user/Documents/../Pictures"))
