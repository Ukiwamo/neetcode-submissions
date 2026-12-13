# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        #分岐を保存して、それより前のstackにあるものより大きければカウントする？

        self.cnt = 0
        def dfs(node, max_so_far):
            if not node:
                return
            if node.val >= max_so_far:
                self.cnt += 1
            max_so_far = max(max_so_far, node.val)
            if node.left:
                dfs(node.left, max_so_far)
            if node.right:
                dfs(node.right, max_so_far)
        dfs(root, root.val)
        return self.cnt
