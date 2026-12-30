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
		