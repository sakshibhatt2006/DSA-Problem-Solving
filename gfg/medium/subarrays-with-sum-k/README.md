# Subarrays with Sum K

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an unsorted array **arr[]** of integers, find the number of subarrays whose sum exactly equal to a given number k.

 **Examples:** 

```
Input: arr[] = [10, 2, -2, -20, 10], k = -10
Output: 3
Explanation: Subarrays: arr[0...3], arr[1...4], arr[3...4] have sum exactly equal to -10.
``` ```
Input: arr[] = [9, 4, 20, 3, 10, 5], k = 33
Output: 2
Explanation: Subarrays: arr[0...2], arr[2...4] have sum exactly equal to 33.

``` ```
Input: arr[] = [1, 3, 5], k = 0
Output: 0
Explanation: No subarray with 0 sum.
```

## Solution

**Language:** Python  
**Runtime:** 0.89 s  
**Memory:** N/A  
**Submitted:** 2026-12-27T14:11:13.085Z  

```py
class Solution:
    def cntSubarrays(self, arr, k):

        count = 0
        prefix_sum = 0

        freq = {0: 1}

        for num in arr:

            prefix_sum += num

            remaining = prefix_sum - k

            if remaining in freq:
                count += freq[remaining]

            freq[prefix_sum] = freq.get(prefix_sum, 0) + 1

        return count
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/subarrays-with-sum-k/1)