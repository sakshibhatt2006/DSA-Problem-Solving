# Maximum Product Subarray

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an integer array `nums`, find a subarray that has the largest product, and return *the product*.

The test cases are generated so that the answer will fit in a **32-bit** integer.

 **Note** that the product of an array with a single element is the value of that element.

 

 **​​​​​​​Example 1:** 

```
Input:
Original
Python
 nums = [2,3,-2,4]
Output: 6
Explanation: [2,3] has the largest product 6.

```

 **Example 2:** 

```
Input: nums = [-2,0,-1]
Output: 0
Explanation: The result cannot be 2, because [-2,-1] is not a subarray.

```

 

 **Constraints:** 

- `1 <= nums.length <= 2 * 104`
- `-10 <= nums[i] <= 10`
- The product of any subarray of `nums` is **guaranteed** to fit in a **32-bit** integer.

## Solution

**Language:** Python  
**Runtime:** 7 ms (beats 93.08%)  
**Memory:** 13.3 MB (beats 6.70%)  
**Submitted:** 2026-12-30T16:02:18.236Z  

```py
class Solution(object):
    def maxProduct(self, nums):
        prefix=1
        suffix=1
        ans=float('-inf')
        n=len(nums)
        for i in range(n):
            if prefix==0:
                prefix=1

            if suffix==0:
                suffix=1

            prefix=prefix*nums[i]
            suffix=suffix*nums[n-1-i]
            ans=max(ans,prefix,suffix)
        return ans

        """
        :type nums: List[int]
        :rtype: int
        """
        
```

---

[View on LeetCode](https://leetcode.com/problems/maximum-product-subarray/)