# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        multi = 1
        l1_sum = 0
        node = l1

        while node:
            l1_sum += node.val * multi
            multi *= 10
            node = node.next

        multi = 1
        l2_sum = 0
        node = l2

        while node:
            l2_sum += node.val * multi
            multi *= 10
            node = node.next

        final = l1_sum + l2_sum

        head = ListNode(final % 10)
        final = final // 10
        curr = head


        while final > 0:
            curr.next = ListNode(final % 10)
            final = final // 10
            curr = curr.next


        return head
        
