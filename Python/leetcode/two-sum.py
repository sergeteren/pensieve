# -*- coding: utf-8 -*-
"""
Created on Fri Feb  7 17:09:33 2020

@author: Julia
"""

given_nums = [2, 7, 11, 15, 19,28]
target = 30

class Solution:
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        holder_dict = {}
        for i, num in enumerate(nums):
            diff = target - num
            print(f"i: {i}, num: {num}, diff: {diff}")
            print(holder_dict)
            
            if diff not in holder_dict:
                holder_dict[num] = i
                print(holder_dict)
            else:
                return [holder_dict[diff], i]

sol = Solution()
output = sol.twoSum(given_nums, target)
print(output)

#
#def twoSum(self, nums, target):
#        seen = {}
#        for i, v in enumerate(nums):
#            remaining = target - v
#            if remaining in seen:
#                return [seen[remaining], i]
#            seen[v] = i
#        return []
