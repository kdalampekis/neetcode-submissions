# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        cur = head 
        counter = 0
        myset = set()
        while cur:
            if cur.val not in myset:
                myset.add(cur.val)
                cur = cur.next
            else:
                counter += 1
                if counter > 2:
                    return True
                cur = cur.next
        return False