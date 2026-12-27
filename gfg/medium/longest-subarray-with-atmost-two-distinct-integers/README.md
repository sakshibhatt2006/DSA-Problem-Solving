# Longest Subarray with Atmost 2 Distinct

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an array **arr[]** consisting of positive integers, your task is to find the length of the longest subarray that contains at most two distinct integers.

 **Examples:** 

```
Input: arr[] = [2, 1, 2]
Output: 3
Explanation: The entire array [2, 1, 2] contains at most two distinct integers (2 and 1). Hence, the length of the longest subarray is 3.
``` ```
Input: arr[] = [3, 1, 2, 2, 2, 2]
Output: 5
Explanation: The longest subarray containing at most two distinct integers is [1, 2, 2, 2, 2], which has a length of 5.
```

## Solution

**Language:** Python  
**Runtime:** 1.11 s  
**Memory:** N/A  
**Submitted:** 2026-12-27T08:49:04.926Z  

```py
class Solution:
    def totalElements(self, arr):
        left = 0
        max_len = 0
        freq = {}

        for right in range(len(arr)):

            freq[arr[right]] = freq.get(arr[right], 0) + 1

            while len(freq) > 2:

                freq[arr[left]] -= 1

                if freq[arr[left]] == 0:
                    del freq[arr[left]]

                left += 1

            max_len = max(max_len, right - left + 1)

        return max_len
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/longest-subarray-with-atmost-two-distinct-integers/1)