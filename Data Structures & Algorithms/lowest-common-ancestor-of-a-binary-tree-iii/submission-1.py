"""
# Definition for a Node.
class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
        self.parent = None
"""

class Solution:
    def lowestCommonAncestor(self, p: 'Node', q: 'Node') -> 'Node':
        parents_of_p = {}
        while(p):
            parents_of_p[p]=p.parent
            p = p.parent
        print(parents_of_p)
        while(q):
            if q.parent in parents_of_p:
                return q.parent
            q = q.parent
        return None
        