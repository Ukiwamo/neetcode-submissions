from collections import Counter
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = Counter(tasks)
        maxf = max(count.values())
        cnt = sum(1 for v in count.values() if v == maxf)
        return max(len(tasks), (maxf - 1) * (n + 1) + cnt)