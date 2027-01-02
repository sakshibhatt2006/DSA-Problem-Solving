# Palindrome Sentence

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a string **s**, check if it is a palindrome sentence or not.

A palindrome sentence is a sequence of characters, such as word, phrase, or series of symbols that reads the same backward as forward after converting all uppercase letters to lowercase and removing all non-alphanumeric characters (including spaces and punctuation).

 **Examples:** 

```
Input: s = "Too hot to hoot"
Output: true
Explanation: If we remove all non-alphanumeric characters and convert all uppercase letters to lowercase, string s will become "toohottohoot" which is a palindrome.
``` ```
Input: s = "Abc 012..## 10cbA"
Output: true
Explanation: If we remove all non-alphanumeric characters and convert all uppercase letters to lowercase, string s will become "abc01210cba" which is a palindrome.
``` ```
Input: s = "ABC $. def01ASDF"
Output: false
Explanation: The processed string becomes "abcdef01asdf", which is not a palindrome.
```

## Solution

**Language:** Python  
**Runtime:** 0.37 s  
**Memory:** N/A  
**Submitted:** 2027-01-02T15:25:46.224Z  

```py
class Solution:
	def isPalinSent(self, s):

        left = 0
        right = len(s) - 1

        while left < right:

            if not s[left].isalnum():
                left += 1
                continue

            if not s[right].isalnum():
                right -= 1
                continue

            if s[left].lower() != s[right].lower():
                return False

            left += 1
            right -= 1

        return True
	# code here
		
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/string-palindromic-ignoring-spaces4723/1)