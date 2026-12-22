class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        charS = defaultdict(int)
        for ch in s: charS[ch]+= 1
        return sum(nsmallest(len(charS) - k, charS.values()))