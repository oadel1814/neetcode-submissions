class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        idx = dict()
        for i, num in enumerate(nums):
            comp = target - num
            if comp in idx:
                return [idx[comp], i]
            idx[num] = i
        return [-1, -1]