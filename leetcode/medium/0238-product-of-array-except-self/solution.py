class Solution(object):
    def productExceptSelf(self, nums):
        n=len(nums)
        res=[0]*n
        res[0]=1

        for i in range(1,n):
            res[i]=res[i-1]*nums[i-1]
        rightProd=1

        for r in range(n-1,-1,-1):
            res[r]=res[r]*rightProd
            rightProd*=nums[r]

        return res
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        