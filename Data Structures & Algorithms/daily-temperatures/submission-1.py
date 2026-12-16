class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        mono = []
        ans = [0] * len(temperatures)

        for i in range(len(temperatures) - 1, -1, -1):
            while mono and temperatures[mono[-1]] <= temperatures[i]:
                mono.pop()
            if mono:
                ans[i] = mono[-1] - i

            mono.append(i)

        return ans