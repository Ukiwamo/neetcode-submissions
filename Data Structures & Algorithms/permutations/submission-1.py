class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        ans = []
        cur = []
        used = set()

        def dfs():
            if len(cur) == len(nums):
                ans.append(cur.copy())
                return
            
            for x in nums:
                if x in used:
                    continue
                cur.append(x)
                used.add(x)
                dfs()
                cur.pop()
                used.remove(x)

        dfs()
        return ans
        



        
