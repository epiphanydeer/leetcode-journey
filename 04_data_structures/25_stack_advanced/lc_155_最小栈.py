# 155. 最小栈
"""
设计一个支持 push ，pop ，top 操作，并能在常数时间内检索到最小元素的栈。

实现 MinStack 类:

 MinStack() 初始化堆栈对象。

 void push(int value) 将元素 value 推入堆栈。

 void pop() 删除堆栈顶部的元素。

 int top() 获取堆栈顶部的元素。

 int getMin() 获取堆栈中的最小元素。
 【解题思路】
 1. 额外空间，时间o1的解决方法，加一个辅助栈，记录最小值若最小就替换否则重复append
"""

from typing import *
from collections import *
from functools import *
from itertools import *
from math import *
import bisect
import heapq


class MinStack(object):

    def __init__(self):
        self.stack = []
        # 哨兵位
        self.minstack = [inf]

    def push(self, value):
        """
        :type value: int
        :rtype: None
        """
        self.stack.append(value)
        self.minstack.append(min(value, self.minstack[-1]))

    def pop(self):
        """
        :rtype: None
        """
        self.stack.pop()
        self.minstack.pop()

    def top(self):
        """
        :rtype: int
        """
        return self.stack[-1]

    def getMin(self):
        """
        :rtype: int
        """
        return self.minstack[-1]


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()

# 快速测试验证
if __name__ == "__main__":
    import json

    obj = MinStack()
    actual = [
        None,  # MinStack()：创建对象，输出占位为 None
        obj.push(-2),
        obj.push(0),
        obj.push(-3),
        obj.getMin(),  # -3
        obj.pop(),
        obj.top(),  # 0
        obj.getMin(),  # -2
    ]

    expected = [None, None, None, None, -3, None, 0, -2]
    print(json.dumps(actual))
    assert actual == expected, f"预期 {expected}，实际 {actual}"
    print("样例通过")
