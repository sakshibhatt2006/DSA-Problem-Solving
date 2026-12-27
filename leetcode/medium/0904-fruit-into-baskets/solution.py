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
        