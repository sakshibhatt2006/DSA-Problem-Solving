# Maximum Product Subarray

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an array  **arr[]**  that contains positive and negative integers (may contain 0 as well). Find the maximum product that we can get in a subarray of arr[].

 **Note:** It is guaranteed that the answer fits in a 32-bit integer.

 **Examples** 

```
Input: arr[] = [-2, 6, -3, -10, 0, 2]
Output: 180
Explanation: The subarray with maximum product is [6, -3, -10] with product = 6 *(-3)* (-10) = 180.
``` ```
Input: arr[] = [-1, -3, -10, 0, 6]
Output: 30
Explanation: The subarray with maximum product is [-3, -10] with product = (-3) * (-10) = 30.
``` ```
Input: arr[] = [2, 3, 4] 
Output: 24 
Explanation: For an array with all positive elements, the result is product of all elements. 
```

## Solution

**Language:** Python  
**Runtime:** 0.29 s  
**Memory:** N/A  
**Submitted:** 2026-12-30T16:03:32.333Z  

```py
class Solution:
	def maxProduct(self, arr: list[int]) -> int:
        prefix=1
        suffix=1
        ans=float('-inf')
        n=len(arr)
        for i in range(n):
            if prefix==0:
                prefix=1

            if suffix==0:
                suffix=1

            prefix=prefix*arr[i]
            suffix=suffix*arr[n-1-i]
            ans=max(ans,prefix,suffix)
        return ans

		# code here
		
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/maximum-product-subarray3604/1)