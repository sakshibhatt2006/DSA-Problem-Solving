# Minimum Size Subarray Sum

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an array of positive integers `nums` and a positive integer `target`, return *the **minimal length** of a **subarray** whose sum is greater than or equal to* `target`. If there is no such subarray, return `0` instead.

 

Original
Python
 **Example 1:** 

```
Input: target = 7, nums = [2,3,1,2,4,3]
Output: 2
Explanation: The subarray [4,3] has the minimal length under the problem constraint.

```

 **Example 2:** 

```
Input: target = 4, nums = [1,4,4]
Output: 1

```

 **Example 3:** 

```
Input: target = 11, nums = [1,1,1,1,1,1,1,1]
Output: 0

```

 

 **Constraints:** 

- `1 <= target <= 109`
- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 104`

 

 **Follow up:** If you have figured out the `O(n)` solution, try coding another solution of which the time complexity is `O(n log(n))`.

## Solution

**Language:** Python  
**Runtime:** 23 ms (beats 92.70%)  
**Memory:** 20 MB (beats 32.30%)  
**Submitted:** 2026-12-27T11:13:47.758Z  

```py
class Solution(object):
    def minSubArrayLen(self, target, nums):
        l=0
        n = len(nums)
        min_length = float('inf')
        summ=0
        for r in range(n):
            summ+=nums[r]
            while summ>=target:
                min_length=min(min_length,r-l+1)
                summ-=nums[l]
                l=l+1
            
        if min_length == float('inf'):
            return 0

        return min_length
                
        """
        :type target: int
        :type nums: List[int]
        :rtype: int
        """
        
```

---

[View on LeetCode](https://leetcode.com/problems/minimum-size-subarray-sum/)