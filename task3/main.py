"""Find sum of all values in binary search tree"""
import sys
from pathlib import Path
from bst import BST
sys.path.insert(0, str(Path(__file__).parent.parent))


def sum_tree(node):
    """Find sum of all values in BST"""
    if node is None:
        return 0
    return node.value + sum_tree(node.left) + sum_tree(node.right)


if __name__ == "__main__":
    bst = BST()
    values = [50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 45]
    for val in values:
        bst.insert(val)

    total = sum_tree(bst.root)
    print(f"Sum of all values: {total}")
