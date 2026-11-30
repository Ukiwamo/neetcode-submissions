class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        for p, s in sorted(zip(position, speed), key = lambda x: x[0], reverse = True):
            time = (target - p) / s
            if stack and stack[-1] >= time: #stackの方が遅かった場合
                continue
            else:
                stack.append(time)
        return len(stack)
