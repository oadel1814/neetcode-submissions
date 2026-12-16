class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)

        def go(l, r):
            if l == r:
                return l if nums[l] == target else -1
            mid = (l + r) // 2
            if nums[mid] == target:
                return mid
            if nums[l] <= nums[mid]:
                if nums[l] <= target and nums[mid] >= target:
                    return go(l, mid)
                else:
                    return go(mid + 1, r)
            else:
                if nums[mid] <= target and nums[r] >= target:
                    return go(mid + 1, r)
                else:
                    return go(l, mid)
        
        return go(0, n - 1) 
