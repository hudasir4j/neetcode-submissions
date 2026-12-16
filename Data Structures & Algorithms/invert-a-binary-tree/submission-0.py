# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        
        if not root:
            return None
        
        q = deque([root])

        while (q):
            tmp = q.popleft()
            tmp.left, tmp.right = tmp.right, tmp.left

            if tmp.left:
                q.append(tmp.left)
            if tmp.right:
                q.append(tmp.right)
        
        return root


