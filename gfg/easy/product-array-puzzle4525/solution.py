class Solution:
    def productExceptSelf(self, arr: list[int]) -> list[int]:
        n=len(arr)
        res=[0]*n
        res[0]=1

        for i in range(1,n):
            res[i]=res[i-1]*arr[i-1]
        rightProd=1

        for r in range(n-1,-1,-1):
            res[r]=res[r]*rightProd
            rightProd*=arr[r]

        return res
        # code here
        