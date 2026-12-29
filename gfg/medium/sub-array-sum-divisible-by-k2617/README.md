# Subarray Sum Divisible By K

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

You are given an integer array **arr[]** and a value **k**. The task is to find the count of all sub-arrays whose **sum** is **divisible by k.** 

 **Examples:** 

```
Input: arr[] = [4, 5, 0, -2, -3, 1], k = 5
Output: 7
Explanation: There are 7 sub-arrays whose sum is divisible by k: [4, 5, 0, -2, -3, 1], [5], [5, 0], [5, 0, -2, -3], [0], [0, -2, -3] and [-2, -3]

``` ```
Input: arr[] = [2, 2, 2, 2, 2, 2], k = 2
Output: 21
Explanation: All subarray sums are divisible by 2

``` ```
Input: arr[] = [-1, -3, 2], k = 5
Output: 0
Explanation: There is no such sub-array whose sum is divisible by k.
```

## Solution

**Language:** Python  
**Runtime:** 0.15 s  
**Memory:** N/A  
**Submitted:** 2026-12-29T18:05:15.737Z  

```py
class Solution:
    # Function to count the number of subarrays with a sum that is divisible by K
    def subCount(self, arr, k):

        count = 0
        prefix_sum = 0

        freq = {0: 1}

        for num in arr:

            prefix_sum += num

            remainder = prefix_sum % k

            if remainder in freq:
                count += freq[remainder]

            freq[remainder] = freq.get(remainder, 0) + 1

        return count
        # Your code goes here
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/sub-array-sum-divisible-by-k2617/1)