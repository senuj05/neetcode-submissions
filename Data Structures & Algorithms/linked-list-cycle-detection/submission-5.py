# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        slow = head
        fast = head

        while fast and fast.next:
            # pointer 1 = move by 1 step
            slow = slow.next

            # pointer 2 = move by 2 steps
            fast = fast.next.next

            # when both pointers equals-> it will be a cycle
            if slow == fast:
                return True

        return False