class Solution(object):
    def findMedianSortedArrays(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: float
        """
        # Ensure nums1 is the shorter array
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        
        m, n = len(nums1), len(nums2)
        low, high = 0, m
        
        while low <= high:
            partition1 = (low + high) // 2
            partition2 = (m + n + 1) // 2 - partition1
            
            # Handle edge cases for partition boundaries
            leftMax1 = float('-inf') if partition1 == 0 else nums1[partition1 - 1]
            rightMin1 = float('inf') if partition1 == m else nums1[partition1]
            leftMax2 = float('-inf') if partition2 == 0 else nums2[partition2 - 1]
            rightMin2 = float('inf') if partition2 == n else nums2[partition2]
            
            # Check if we found the correct partition
            if leftMax1 <= rightMin2 and leftMax2 <= rightMin1:
                # If total length is even
                if (m + n) % 2 == 0:
                    return (max(leftMax1, leftMax2) + min(rightMin1, rightMin2)) / 2.0
                # If total length is odd
                else:
                    return float(max(leftMax1, leftMax2))
            # Move partitions if not correct
            elif leftMax1 > rightMin2:
                high = partition1 - 1
            else:
                low = partition1 + 1
        
        return -1.0