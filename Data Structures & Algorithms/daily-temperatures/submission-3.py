class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = []
        for i, p in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < p:
                prev_i = stack.pop()
                res[prev_i] = i - prev_i
            stack.append(i)
        return res