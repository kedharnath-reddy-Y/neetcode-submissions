class Solution:
    def sortArrayByParity(self, nums: List[int]) -> List[int]:
        num,numm=[],[]
        for ch in nums:
            if ch%2==0:
                num.append(ch)
            else:
                numm.append(ch)
        return num+numm


        