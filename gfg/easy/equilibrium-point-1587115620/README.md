# Equilibrium Point

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array of integers **arr[]**, the task is to find the first equilibrium point in the array.

The equilibrium point in an array is an index (0-based indexing) such that the sum of all elements before that index is the same as the sum of elements after it. Return -1 if no such point exists. 

 **Examples:** 

```
Input: arr[] = [1, 2, 0, 3]
Output: 2 
Explanation: The sum of left of index 2 is 1 + 2 = 3 and sum on right of index 2 is 3.
``` ```
Input: arr[] = [1, 1, 1, 1]
Output: -1
Explanation: There is no equilibrium index in the array.

``` ```
Input: arr[] = [-7, 1, 5, 2, -4, 3, 0]
Output: 3
Explanation: The sum of left of index 3 is -7 + 1 + 5 = -1 and sum on right of index 3 is -4 + 3 + 0 = -1.
```

## Solution

**Language:** Python  
**Runtime:** 0.79 s  
**Memory:** N/A  
**Submitted:** 2026-12-29T18:07:36.616Z  

```py
class Solution:
    def findEquilibrium(self, arr: list[int]) -> int:
    

        total_sum = sum(arr)
        left_sum = 0

        for i in range(len(arr)):

            right_sum = total_sum - left_sum - arr[i]

            if left_sum == right_sum:
                return i

            left_sum += arr[i]

        return -1
        # code here
        
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/equilibrium-point-1587115620/1)