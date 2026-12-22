class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        n=len(nums)
        k=0
        for num in nums:
            if num!=0:
                nums[k]=num
                k+=1
        for i in range(k,n):
            nums[i]=0
        
        