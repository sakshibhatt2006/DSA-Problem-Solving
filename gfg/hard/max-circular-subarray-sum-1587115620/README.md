# Max Circular Subarray Sum

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

Given a circular array **arr[]**, find the maximum possible sum of a non-empty contiguous subarray.

In a circular array, a subarray can either be a normal contiguous subarray or wrap around from the end of the array to the beginning.

Return the maximum subarray sum considering both cases.

 **Examples:** 

```
Input: arr[] = [8, -8, 9, -9, 10, -11, 12]
Output: 22
Explanation: The maximum-sum circular subarray is [12, 8, -8, 9, -9, 10]. It wraps around from the last element to the beginning of the array. Its sum is 12 + 8 - 8 + 9 - 9 + 10 = 22.
``` ```
Input: arr[] = [10, -3, -4, 7, 6, 5, -4, -1]
Output: 23
Explanation: Maximum sum of the circular subarray is 23. The subarray is [7, 6, 5, -4, -1, 10].

``` ```
Input: arr[] = [5, -2, 3, 4]
Output: 12
Explanation: The circular subarray [3, 4, 5] gives the maximum sum of 12.
```

## Solution

**Language:** Python  
**Runtime:** 0.2 s  
**Memory:** N/A  
**Submitted:** 2027-01-02T07:49:28.908Z  

```py
class Solution:
    def maxCircularSum(self, arr):

        total = sum(arr)

        max_sum = arr[0]
        min_sum = arr[0]

        curr_max = 0
        curr_min = 0

        for num in arr:

            curr_max = max(num, curr_max + num)
            max_sum = max(max_sum, curr_max)

            curr_min = min(num, curr_min + num)
            min_sum = min(min_sum, curr_min)

        if max_sum < 0:
            return max_sum

        return max(max_sum, total - min_sum)
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/max-circular-subarray-sum-1587115620/1)