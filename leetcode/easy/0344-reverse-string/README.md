# Reverse String

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Write a function that reverses a string. The input string is given as an array of characters `s`.

You must do this by modifying the input array in-place with `O(1)` extra memory.

 

Original
Python
 **Example 1:** 

```
Input: s = ["h","e","l","l","o"]
Output: ["o","l","l","e","h"]

```

 **Example 2:** 

```
Input: s = ["H","a","n","n","a","h"]
Output: ["h","a","n","n","a","H"]

```

 

 **Constraints:** 

- `1 <= s.length <= 105`
- `s[i]` is a printable ascii character.

## Solution

**Language:** Python  
**Runtime:** 3 ms (beats 63.19%)  
**Memory:** 19.9 MB (beats 18.83%)  
**Submitted:** 2027-01-02T12:31:20.952Z  

```py
class Solution(object):
    def reverseString(self, s):
        n=len(s)
        left=0
        right=n-1
        while left<right:
            s[left],s[right]=s[right],s[left]

            left+=1
            right-=1

        """
        :type s: List[str]
        :rtype: None Do not return anything, modify s in-place instead.
        """
        
```

---

[View on LeetCode](https://leetcode.com/problems/reverse-string/)