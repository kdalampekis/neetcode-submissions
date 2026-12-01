# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        head_1 = list1
        head_2 = list2
        dummy = ListNode()
        new = []
        cur1 = head_1
        cur2 = head_2
        while cur1 and cur2:
            if (cur1.val < cur2.val):
                new.append(cur1.val)
                cur1 = cur1.next
            elif (cur1.val > cur2.val):
                new.append(cur2.val)
                cur2 = cur2.next
            else:
                new.append(cur1.val)
                new.append(cur2.val)
                cur1 = cur1.next
                cur2 = cur2.next
                
        if cur1 == None:
            while cur2:
                new.append(cur2.val)
                cur2 = cur2.next
        if cur2 == None:
            while cur1:
                new.append(cur1.val)
                cur1 = cur1.next

        cur = dummy
        for v in new:
            cur.next = ListNode(v)  
            cur = cur.next
            cur.val = v  
        return dummy.next




