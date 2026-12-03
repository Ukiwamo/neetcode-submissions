class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums, reverse = False)
        arr = []
        n = len(nums)

        for d in range(n-2):
            if d > 0 and nums[d] == nums[d-1]:
                continue
            l, r = d + 1, n - 1
            while l < r:
                total = nums[d] + nums[l] + nums[r]
                if total > 0:
                    r -= 1
                elif total < 0:
                    l += 1
                else:
                    arr.append([nums[d], nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l-1]:
                        l += 1
        return arr

