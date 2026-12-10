class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        hashmap = {}

        for i in range(len(nums)):
            hashmap[nums[i]] = i

        for a, b in operations:
            idx = hashmap[a]
            nums[idx] = b
            del hashmap[a]
            hashmap[b] = idx
        return nums