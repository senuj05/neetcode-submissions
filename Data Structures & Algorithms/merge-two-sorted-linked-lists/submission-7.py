# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        #  start with 2 base cases: if list1 is empty , we return list2
        if not list1:
            return list2

        if not list2:
            return list1
        # choosing the smaller head
        # list1 head is smaller or equal, it witll be first in the result
        if list1.val <= list2.val:
            # figuring out the next one
            list1.next = self.mergeTwoLists(list1.next, list2)
            return list1

        if list2.val <= list1.val:
            list2.next = self.mergeTwoLists(list1, list2.next)
            return list2