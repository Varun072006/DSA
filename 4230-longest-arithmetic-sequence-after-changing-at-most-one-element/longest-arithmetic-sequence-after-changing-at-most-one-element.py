class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        res, l = 2, 0
        d = nums[1] - nums[0]
        r = 2

        while r < n:
            d2 = nums[r] - nums[r - 1]
            if d2 == d:
                r += 1
                continue
            if r + 1 < n and nums[r + 1] - nums[r - 1] == 2 * d:
                i = r + 2
                while i < n and nums[i] - nums[i - 1] == d:
                    i += 1
                res = max(res, i - l)
                if i > r + 2:
                    l = r + 1
                    r = i
                    continue
            elif l > 1 and nums[l] - nums[l - 2] == 2 * d:
                res = max(res, r - l + 2)
            else:
                res = max(res, r - l + 1)
            d = d2
            l = r - 1
            r += 1
        if l > 1 and nums[l] - nums[l - 2] == 2 * d:
            res = max(res, n - l + 2)
        else:
            res = max(res, n - l + (l > 0))
        return res