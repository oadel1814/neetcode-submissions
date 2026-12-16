class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)
        char_set = set(s)
        ans = 0

        for c in char_set:
            cnt, l = 0, 0
            for r in range(n):
                if s[r] == c:
                    cnt += 1
                while r - l + 1 - cnt > k:
                    if s[l] == c:
                        cnt -= 1
                    l += 1
                ans = max(ans, r - l + 1)
        return ans
