class Solution:
    def cntSubarrays(self, arr, k):

        count = 0
        prefix_sum = 0

        freq = {0: 1}

        for num in arr:

            prefix_sum += num

            remaining = prefix_sum - k

            if remaining in freq:
                count += freq[remaining]

            freq[prefix_sum] = freq.get(prefix_sum, 0) + 1

        return count