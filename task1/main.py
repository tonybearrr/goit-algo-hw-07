"""Find maximum value in binary search tree"""
import sys
from pathlib import Path
from bst import BST
sys.path.insert(0, str(Path(__file__).parent.parent))


def find_max(node):
    """Find maximum value in BST"""
    if node is None:
        return None
    while node.right is not None:
        node = node.right
    return node.value


if __name__ == "__main__":
    bst = BST()
    values = [50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 45]
    for val in values:
        bst.insert(val)

    max_val = find_max(bst.root)
    print(f"Maximum value: {max_val}")
