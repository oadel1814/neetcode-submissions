class Solution:
    def findMin(self, nums: List[int]) -> int:
        n = len(nums)
        def go(l, r):
            if l == r: 
                return nums[l]
            mid = (l + r) // 2
            if nums[l] <= nums[r]:
                return nums[l]
            if nums[mid] > nums[r]:
                return go(mid + 1, r)
            return go(l, mid)

        return go(0, n - 1)