# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertionSortList(self, head):
        x = ListNode(0)
        curr = head

        while curr:
            prev = x

            while prev.next and prev.next.val < curr.val:
                prev = prev.next

            next_node = curr.next
            curr.next = prev.next
            prev.next = curr
            curr = next_node

        return x.next