class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        pre, suf = [1] * n, [1] * n

        pre[0] = nums[0]
        for i in range(1, n):
            pre[i] = nums[i] * pre[i - 1]

        suf[n - 1] = nums[-1]
        for i in range(n - 2, -1, -1):
            suf[i] = nums[i] * suf[i + 1]

        res = []
        for i in range(n):
            if i == 0:
                res.append(suf[i + 1])
            elif i == n - 1:
                res.append(pre[i - 1])
            else:
                res.append(pre[i - 1] * suf[i + 1])

        return res
