# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # create 2 pointers
        slow = head;
        fast = head;

        while fast and fast.next:
            # slow will move 1 step at a time
            slow = slow.next;
            # fast will move 2 steps at a time
            fast = fast.next.next;
            # when both are in the cycle, both pointers will overlaps each other. this will be a cycle
            if slow == fast:
                return True
        return False
        