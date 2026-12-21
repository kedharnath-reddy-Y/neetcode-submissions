class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        maxCon=0
        count=0

        for num in nums:
            if num==1:
                count+=1
            else:
                maxCon=max(maxCon,count)
                count=0
        return max(maxCon,count)
        