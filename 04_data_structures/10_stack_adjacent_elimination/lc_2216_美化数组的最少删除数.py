# 2216. 美化数组的最少删除数
"""
给你一个下标从 0 开始的整数数组 nums ，如果满足下述条件，则认为数组 nums 是一个 美丽数组 ：

 nums.length 为偶数

 对所有满足 i % 2 == 0 的下标 i ，nums[i] != nums[i + 1] 均成立

注意，空数组同样认为是美丽数组。

你可以从 nums 中删除任意数量的元素。当你删除一个元素时，被删除元素右侧的所有元素将会向左移动一个单位以填补空缺，而左侧的元素将会保持 不变 。

返回使 nums 变为美丽数组所需删除的 最少 元素数目。
【解题思路】
1. 看奇数位置的数是否跟前面的相等，相等就不加，最后再判断长度是否为奇数
"""

from typing import *
from collections import *
from functools import *
from itertools import *
from math import *
import bisect
import heapq


class Solution(object):
    def minDeletion(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        stack = []
        for i in nums:
            if len(stack) % 2 != 0 and stack[-1] == i:
                continue
            else:
                stack.append(i)
        if len(stack) % 2 != 0:
            stack.pop()
        return len(nums) - len(stack)


# 快速测试验证
if __name__ == "__main__":
    solution = Solution()
    print(solution.minDeletion(nums=[1, 1, 2, 3, 5]))
    print(solution.minDeletion(nums=[1, 1, 2, 2, 3, 3]))
