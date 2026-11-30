# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        values = []
        cur = head
        while cur:
            values.append(cur.val)       # read the value
            cur = cur.next               # move forward

        dummy = ListNode()
        cur = dummy
        for v in reversed(values):       # go through the values backwards
            cur.next = ListNode(v)       # create a node and attach it
            cur = cur.next               # move to the new node
        return dummy.next


class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        cur = head
        while cur:
            nxt = cur.next      # 1. save the way forward
            cur.next = prev     # 2. flip the arrow
            prev = cur          # 3. move prev forward
            cur = nxt           # 4. move cur forward
        return prev