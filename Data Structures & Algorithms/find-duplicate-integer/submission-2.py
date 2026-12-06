class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        stock = set()
        for num in nums:
            if num in stock:
                return num
            else:
                stock.add(num)
            