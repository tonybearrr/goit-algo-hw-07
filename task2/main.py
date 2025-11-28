"""Find minimum value in binary search tree"""
import sys
from pathlib import Path
from bst import BST
sys.path.insert(0, str(Path(__file__).parent.parent))


def find_min(node):
    """Find minimum value in BST"""
    if node is None:
        return None
    while node.left is not None:
        node = node.left
    return node.value


if __name__ == "__main__":
    bst = BST()
    values = [50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 45]
    for val in values:
        bst.insert(val)

    min_val = find_min(bst.root)
    print(f"Minimum value: {min_val}")
