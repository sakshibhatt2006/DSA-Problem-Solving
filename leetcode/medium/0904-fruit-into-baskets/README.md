# Fruit Into Baskets

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

You are visiting a farm that has a single row of fruit trees arranged from left to right. The trees are represented by an integer array `fruits` where `fruits[i]` is the **type** of fruit the `ith` tree produces.

You want to collect as much fruit as possible. However, the owner has some strict rules that you must follow:

- You only have **two** baskets, and each basket can only hold a **single type** of fruit. There is no limit on the amount of fruit each basket can hold.
- Starting from any tree of your choice, you must pick **exactly one fruit** from **every** tree (including the start tree) while moving to the right. The picked fruits must fit in one of your baskets.
- Once you reach a tree with fruit that cannot fit in your baskets, you must stop.

Given the integer array `fruits`, return *the **maximum** number of fruits you can pick*.

 

 **Example 1:** 

```
Input: fruits = [1,2,1]
Output: 3
Explanation: We can pick from all 3 trees.

```

 **Example 2:** 

```
Input: fruits = [0,1,2,2]
Output: 3
Explanation: We can pick from trees [1,2,2].
If we had started at the first tree, we would only pick from trees [0,1].

```

 **Example 3:** 

```
Input: fruits = [1,2,3,2,2]
Output: 4
Explanation: We can pick from trees [2,3,2,2].
If we had started at the first tree, we would only pick from trees [1,2].

```

 

 **Constraints:** 

- `1 <= fruits.length <= 105`
- `0 <= fruits[i] < fruits.length`

## Solution

**Language:** Python  
**Runtime:** 238 ms (beats 80.56%)  
**Memory:** 17 MB (beats 30.89%)  
**Submitted:** 2026-12-27T08:48:27.469Z  

```py
class Solution(object):
    def totalFruit(self, fruits):
        left=0
        max_length=0
        basket={}
        for right in range(len(fruits)):
            basket[fruits[right]]=basket.get(fruits[right],0)+1
            if len(basket)>2:
                basket[fruits[left]]-=1
                if basket[fruits[left]]==0:
                    del basket[fruits[left]]
                left+=1
            max_length=max(max_length,right-left+1)
        return max_length


        """
        :type fruits: List[int]
        :rtype: int
        """
        
```

---

[View on LeetCode](https://leetcode.com/problems/fruit-into-baskets/)