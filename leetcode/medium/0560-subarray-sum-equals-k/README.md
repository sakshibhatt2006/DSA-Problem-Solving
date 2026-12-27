# Subarray Sum Equals K

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an array of integers `nums` and an integer `k`, return *the total number of subarrays whose sum equals to* `k`.

A subarray is a contiguous **non-empty** sequence of elements within an array.

 

Original
Python
 **Example 1:** 

```
Input: nums = [1,1,1], k = 2
Output: 2

```

 **Example 2:** 

```
Input: nums = [1,2,3], k = 3
Output: 2

```

 

 **Constraints:** 

- `1 <= nums.length <= 2 * 104`
- `-1000 <= nums[i] <= 1000`
- `-107 <= k <= 107`

## Solution

**Language:** Python  
**Runtime:** 35 ms (beats 82.23%)  
**Memory:** 14.6 MB (beats 36.68%)  
**Submitted:** 2026-12-27T14:05:42.641Z  

```py
class Solution(object):
    def subarraySum(self, nums, k):
        count=0
        prefix_sum=0
        freq={0:1}
        for num in nums:
            prefix_sum+=num
            remaining=prefix_sum-k
            if remaining in freq:
                count+=freq[remaining]
            freq[prefix_sum]=freq.get(prefix_sum,0)+1
        return count

        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        
```

---

[View on LeetCode](https://leetcode.com/problems/subarray-sum-equals-k/)