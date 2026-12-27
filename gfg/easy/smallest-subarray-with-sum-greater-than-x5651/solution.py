class Solution:
    def smallestSubWithSum(self, arr, x):

        n = len(arr)

        left = 0
        total = 0
        min_length = float('inf')

        for right in range(n):

            total += arr[right]

            while total > x:

                min_length = min(min_length, right - left + 1)

                total -= arr[left]
                left += 1

        if min_length == float('inf'):
            return 0

        return min_length