# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSubPath(self, head: ListNode | None, root: TreeNode | None) -> bool:
        @cache
        def helper(treenode,listnode):
            if listnode==None:
                return True
            if treenode==None:
                return False
            if treenode.val==listnode.val:
                return helper(treenode.left,listnode.next) or helper(treenode.right,listnode.next) or helper(treenode.left,head) or helper(treenode.right,head)
            return helper(treenode.left,head) or helper(treenode.right,head)
        return helper(root,head)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna