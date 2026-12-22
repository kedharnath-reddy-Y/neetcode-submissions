class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        numSet1=set(nums1)
        numSet2=set(nums2)
        res=[]
        for num in numSet1:
            if num in numSet2:
                res.append(num)

        return res
     
        