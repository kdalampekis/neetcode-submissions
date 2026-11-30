class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        a, b = nums1, nums2
        if len(a) > len(b):
            a, b = b, a                      # το a είναι πάντα ο μικρότερος

        m, n = len(a), len(b)
        half = (m + n + 1) // 2              # μέγεθος της αριστερής μισής
        left, right = 0, m                   # εύρος για το i

        while left <= right:
            i = (left + right) // 2          # πόσα παίρνω από τον a
            j = half - i                     # πόσα παίρνω από τον b

            a_left  = a[i - 1] if i > 0 else float('-inf')
            a_right = a[i]     if i < m else float('inf')
            b_left  = b[j - 1] if j > 0 else float('-inf')
            b_right = b[j]     if j < n else float('inf')

            if a_left <= b_right and b_left <= a_right:
                # σωστός χωρισμός
                if (m + n) % 2 == 1:
                    return max(a_left, b_left)
                return (max(a_left, b_left) + min(a_right, b_right)) / 2
            elif a_left > b_right:
                right = i - 1                # πήρα πολλά από τον a
            else:
                left = i + 1                 # πήρα λίγα από τον a


                