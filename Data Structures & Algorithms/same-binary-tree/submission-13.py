# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        q1 = deque()
        q2 = deque()
        q1_list = []
        q2_list = []

        if not p and not q:
            return True
        if not p or not q or p.val != q.val:
            return False
        q1.append(p)
        q1_list.append(p.val)
        q2.append(q)
        q2_list.append(q.val)
        # else:
            # print("what?")
            # return False
        

        while q1 and q2:
            for i in range(len(q1)):
                node1 = q1.popleft()
                node2 = q2.popleft()
                if node1.left:
                    q1.append(node1.left)
                    q1_list.append(node1.left.val)
                else:
                    # q1.append(None)
                    # q1_list.append("None")
                    q1_list.append(None)
                if node1.right:
                    q1.append(node1.right)
                    q1_list.append(node1.right.val)
                else:
                    # q1.append(None)
                    # q1_list.append("None")
                    q1_list.append(None)
                if node2.left:
                    q2.append(node2.left)
                    q2_list.append(node2.left.val)
                else:
                    # q2.append(None)
                    # q2_list.append("None")
                    q2_list.append(None)
                if node2.right:
                    q2.append(node2.right)
                    q2_list.append(node2.right.val)
                else:
                    # q2.append(None)
                    # q2_list.append("None")
                    q2_list.append(None)
            if q1_list != q2_list:
                # print(q1)
                # print(q2)
                return False
        # print(q1_list)
        # print(q2_list)
        # else:
        return True
            