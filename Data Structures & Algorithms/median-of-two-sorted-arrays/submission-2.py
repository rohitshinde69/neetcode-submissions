class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        for num in nums2:
            nums1.append(num)
        nums1.sort()

        n=len(nums1)
        if n % 2 == 0:
            med = (nums1[(n//2)] + nums1[(n//2)-1])/2 
            return med
        else:
            med = nums1[((n+1)//2)-1]
            return med

        
        

