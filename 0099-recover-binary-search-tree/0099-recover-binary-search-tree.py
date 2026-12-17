# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def recoverTree(self, root):
        first = second = prev = None
        curr = root

        while curr:

            if curr.left is None:

                # Check for incorrect order
                if prev and prev.val > curr.val:
                    if first is None:
                        first = prev
                    second = curr

                prev = curr
                curr = curr.right

            else:
                # Find inorder predecessor
                pred = curr.left

                while pred.right and pred.right != curr:
                    pred = pred.right

                if pred.right is None:
                    # Create temporary link
                    pred.right = curr
                    curr = curr.left

                else:
                    # Remove temporary link
                    pred.right = None

                    # Check for incorrect order
                    if prev and prev.val > curr.val:
                        if first is None:
                            first = prev
                        second = curr

                    prev = curr
                    curr = curr.right

        # Swap the two incorrect values
        first.val, second.val = second.val, first.val
