class Solution(object):
    def merge(self, nums1, m, nums2, n):
        a=nums1[:m]+nums2
        a.sort()
        nums1[:]=a
        