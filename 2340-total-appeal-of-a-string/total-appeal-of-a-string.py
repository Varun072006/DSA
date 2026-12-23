class Solution:
    def appealSum(self, s: str) -> int:
        lastMap = {s[0]: 0}
        prev, curr, res = 1, 0, 1
        
        for i in range(1, len(s)):
            if s[i] in lastMap:
                curr = prev + (i - lastMap[s[i]])
            else:
                curr = prev + (i + 1)
            res += curr
            prev = curr
            lastMap[s[i]] = i
        return res