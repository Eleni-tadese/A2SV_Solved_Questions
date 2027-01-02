# Definition for singly-linked list.
class Solution:
    def insertionSortList(self, head):
        if not head:
            return head

        dummy = ListNode(0)
        dummy.next = head

        prev = head
        curr = head.next

        while curr:

            if prev.val <= curr.val:
                prev = curr
                curr = curr.next
                continue

            pos = dummy

            while pos.next.val < curr.val:
                pos = pos.next

            prev.next = curr.next
            curr.next = pos.next
            pos.next = curr

            curr = prev.next

        return dummy.next