# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        
        qp = deque([p])
        qq = deque([q])

        while (qp and qq):
            one = qp.popleft()
            two = qq.popleft()

            if not one and not two:
                continue
            
            if (one == None and two != None) or (two == None and one != None):
                return False
            
            if one.val != two.val:
                return False

            qp.append(one.left)
            qq.append(two.left)

            qp.append(one.right)
            qq.append(two.right)
        
        return True


