# Subarray Sums Divisible by K

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an integer array `nums` and an integer `k`, return *the number of non-empty **subarrays** that have a sum divisible by* `k`.

A **subarray** is a **contiguous** part of an array.

 

Original
Python
 **Example 1:** 

```
Input: nums = [4,5,0,-2,-3,1], k = 5
Output: 7
Explanation: There are 7 subarrays with a sum divisible by k = 5:
[4, 5, 0, -2, -3, 1], [5], [5, 0], [5, 0, -2, -3], [0], [0, -2, -3], [-2, -3]

```

 **Example 2:** 

```
Input: nums = [5], k = 9
Output: 0

```

 

 **Constraints:** 

- `1 <= nums.length <= 3 * 104`
- `-104 <= nums[i] <= 104`
- `2 <= k <= 104`

## Solution

**Language:** Python  
**Runtime:** 33 ms (beats 75.34%)  
**Memory:** 14.9 MB (beats 31.08%)  
**Submitted:** 2026-12-29T18:04:27.047Z  

```py
class Solution(object):
    def subarraysDivByK(self, nums, k):

        count = 0
        prefix_sum = 0

        freq = {0: 1}

        for num in nums:

            prefix_sum += num

            remainder = prefix_sum % k

            if remainder in freq:
                count += freq[remainder]

            freq[remainder] = freq.get(remainder, 0) + 1

        return count

        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        
```

---

[View on LeetCode](https://leetcode.com/problems/subarray-sums-divisible-by-k/)