# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root == None:
            return []

        q = deque([root])
        res = []

        while q:
            curr_lvl = []
            lvl_size = len(q)

            for _ in range(lvl_size):
                tmp = q.popleft()
                curr_lvl.append(tmp.val)

                if tmp.left:
                    q.append(tmp.left)
                if tmp.right:
                    q.append(tmp.right)
            
            res.append(curr_lvl)
        
        return res