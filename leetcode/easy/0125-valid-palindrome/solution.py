class Solution(object):
    def isPalindrome(self, s):
        new=""
        for ch in s:
            if ch.isalnum():
                new+=ch.lower()

        rev=new[::-1]
        return new==rev
        """
        :type s: str
        :rtype: bool
        """
        