class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        def ok(k):
            need = 0
            for p in piles:
                need += math.ceil(p / k)
            return need <= h

        l, r = 1, max(piles)
        ans = r
        while l <= r:
            k = (l + r) // 2
            if ok(k):
                ans = k
                r = k - 1
            else:
                l = k + 1
        return ans       
