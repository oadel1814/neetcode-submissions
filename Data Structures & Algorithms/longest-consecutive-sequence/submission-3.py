class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = defaultdict(int)
        for num in nums:
            seen[num] = 1
        
        ans = 0
        for num in nums:
            if not seen[num + 1]:
                cnt = 1
                cur = num
                while seen[cur - 1]:
                    cnt += 1
                    cur -= 1
                ans = max(ans, cnt)
        return ans