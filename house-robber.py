# -*- coding: utf-8 -*-
"""
Created on Sat Feb  8 21:53:55 2020

"""

aws_access_key_id = 'AKIAIOSFODNN7EXAMPLE'
aws_secret_access_key = 'wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY'


class Solution:
    
    def rob(self, nums):
        
        last, now = 0, 0
        
        for i in nums: last, now = now, max(last + i, now)
                
        return now
    
    def robb(self, nums):
    # Base Case: nums[0] = nums[0]
    # nums[1] = max(nums[0], nums[1])
    # nums[k] = max(k + nums[k-2], nums[k-1])

        # Approach 1:- Construct dp table
        if not nums: return 0
        if len(nums) == 1: return nums[0]
        
        dp = [0] * len(nums)
        print(dp)
        dp[0] = nums[0]
        print(dp)
        dp[1] = max(nums[0], nums[1])
        print(dp)
        for i in range(2, len(nums)):
            print(f'iiiiiiiiiiiiiiiiiiiiiiiiiii: {i}')
            print(f'nums[i]: {nums[i]}, dp[i-2]: {dp[i-2]}, dp[i-1]: {dp[i-1]}')
            dp[i] = max(nums[i] + dp[i-2], dp[i-1])
            print(f'dp[i]: {dp[i]}')
            print(dp)
        return dp[-1] # return the last element

        
        # Approach 2:- Constant space use two variables and compute the max respectively
#        prev = curr = 0
#        for num in nums:
#          temp = prev # This represents the nums[i-2]th value
#          prev = curr # This represents the nums[i-1]th value
#          curr = max(num + temp, prev) # Here we just plug into the formula
#        return curr
    
inp = [2,7,1,9,11]
sol = Solution()
result = sol.robb(inp)
print (result)
