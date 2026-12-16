class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        best = 2
        p = -(nums[0] <= nums[1])
        j = p + 1

        for i in range(2, n):
            if nums[i - 1] > nums[i]:
                best = max(best, i - p)
                p = j if (nums[i - 2] <= nums[i] or
                          i + 1 < n and nums[i - 1] <= nums[i + 1]) else i - 1
                j = i
        return n if p < 0 else max(best, n - p)