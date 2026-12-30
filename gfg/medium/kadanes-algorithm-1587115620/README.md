# Kadane's Algorithm

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an integer array **arr[]**, find the maximum sum of a contiguous subarray (containing at least one element).

 **Examples:** 

```
Input: arr[] = [2, 3, -8, 7, -1, 2, 3]
Output: 11
Explanation: The subarray [7, -1, 2, 3] has the largest sum 11.

``` ```
Input: arr[] = [-2, -4]
Output: -2
Explanation: The subarray [-2] has the largest sum -2.
``` ```
Input: arr[] = [5, 4, 1, 7, 8]
Output: 25
Explanation: The subarray [5, 4, 1, 7, 8] has the largest sum 25.
```

## Solution

**Language:** Python  
**Runtime:** 0.7 s  
**Memory:** N/A  
**Submitted:** 2026-12-30T15:16:58.578Z  

```py
class Solution:
    def maxSubarraySum(self, arr: list[int]) -> int:
        

        curr_sum = arr[0]
        max_sum = arr[0]

        for i in range(1, len(arr)):

            curr_sum = max(arr[i], curr_sum + arr[i])

            max_sum = max(max_sum, curr_sum)

        return max_sum
        # Code here
        
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/kadanes-algorithm-1587115620/1)