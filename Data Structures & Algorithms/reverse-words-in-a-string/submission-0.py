class Solution:
    def reverseWords(self, s: str) -> str:
        ans=[]
        words=s.split()

        while words:
            ans.append(words.pop())
        return (" ".join(ans))
        
        
