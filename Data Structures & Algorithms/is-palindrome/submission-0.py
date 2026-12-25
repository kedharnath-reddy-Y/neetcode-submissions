class Solution:
    def isPalindrome(self, s: str) -> bool:
        newString=""
        for ch in s.lower():
            if ch.isalnum():
                newString+=ch
        left=0
        right=len(newString)-1
        while left<right:
            if newString[left]!=newString[right]:
                return False
            left+=1
            right-=1
        else:
            return True
        