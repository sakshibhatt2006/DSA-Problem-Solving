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