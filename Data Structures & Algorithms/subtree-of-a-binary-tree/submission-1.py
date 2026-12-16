# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        
        def CompareTwo(q: Optional[TreeNode], p: Optional[TreeNode]) -> bool:
            if ((q == None and p != None) or (q != None and p == None)):
                return False
            if (q == None and p == None):
                return True
            if (q.val != p.val):
                return False
            return CompareTwo(q.left, p.left) and CompareTwo(q.right, p.right)
        
        q = deque([root])

        while q:
            node = q.popleft()
            if not node:
                continue
            if CompareTwo(node, subRoot):
                return True
            
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
            

        return False