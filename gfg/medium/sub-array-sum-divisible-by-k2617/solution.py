class Solution:
    # Function to count the number of subarrays with a sum that is divisible by K
    def subCount(self, arr, k):

        count = 0
        prefix_sum = 0

        freq = {0: 1}

        for num in arr:

            prefix_sum += num

            remainder = prefix_sum % k

            if remainder in freq:
                count += freq[remainder]

            freq[remainder] = freq.get(remainder, 0) + 1

        return count
        # Your code goes here