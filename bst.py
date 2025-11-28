"""Binary search tree implementation"""


class Node:
    """Node in binary search tree"""
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BST:
    """Binary search tree"""
    def __init__(self):
        self.root = None

    def insert(self, value):
        """Insert value into binary search tree"""
        if self.root is None:
            self.root = Node(value)
        else:
            self._insert(self.root, value)

    def _insert(self, node, value):
        """Helper function to insert value into binary search tree"""
        if value < node.value:
            if node.left is None:
                node.left = Node(value)
            else:
                self._insert(node.left, value)
        else:
            if node.right is None:
                node.right = Node(value)
            else:
                self._insert(node.right, value)
