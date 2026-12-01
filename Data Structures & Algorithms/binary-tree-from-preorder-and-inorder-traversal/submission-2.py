# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        n = len(preorder)
        inorder_map = {val : idx for idx, val in enumerate(inorder)}
        self.count = 0


        def helper(left, right):
            if left > right:
                return None
            
            root = TreeNode()
            root.val = preorder[self.count]
            self.count += 1
            mid = inorder_map[root.val]
            root.left = helper(left, mid - 1)
            root.right = helper(mid + 1, right)
            return root
        return helper(0, n - 1)