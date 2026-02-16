class Solutions:
    def findMedianSortedArrays(self, nums1, nums2):
        m=len(nums1)
        n=len(nums2)
        a=nums1+nums2
        a.sort()
        length=len(a)
        if length==1:
             return float(a[0])
        if length%2==1:
            return float(a[length//2])
        else:
            return (a[length // 2-1] + a[length // 2]) /2.0
nums1 = list(map(int, input("Enter first sorted array: ").split()))
nums2 = list(map(int, input("Enter second sorted array: ").split()))

s = Solutions()
print("Median:", s.findMedianSortedArrays(nums1, nums2))



