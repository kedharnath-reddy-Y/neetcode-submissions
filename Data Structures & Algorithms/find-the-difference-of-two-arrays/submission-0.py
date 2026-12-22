class Solution:
    def findDifference(self, nums1: List[int], nums2: List[int]) -> List[List[int]]:
        numSet1,numSet2=set(nums1),set(nums2)
        res1,res2=[],[]

        for num in numSet1:
            if num not in numSet2:
                res1.append(num)
        for num in numSet2:
            if num not in numSet1:
                res2.append(num)
        return [res1,res2]



        