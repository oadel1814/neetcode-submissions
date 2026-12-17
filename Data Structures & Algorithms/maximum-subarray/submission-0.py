class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        ans = -math.inf

        all_neg = True
        for num in nums:
            if num >= 0:
                all_neg = False
                break
        if all_neg:
            return max(nums)

        cur = 0
        for num in nums:
            cur += num
            if cur < 0:
                cur = 0
            ans = max(ans, cur)
        return ans
