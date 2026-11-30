class TreeNode:
    def __init__(self, key, val, left=None, right=None, parent=None):
        self.key = key
        self.payload = val
        self.leftChild = left
        self.rightChild = right
        self.parent = parent

    def hasLeftChild(self):
        return self.leftChild is not None

    def hasRightChild(self):
        return self.rightChild is not None


class BinarySearchTree:
    def __init__(self):
        self.root = None
        self.size = 0

    def length(self):
        return self.size

    def __len__(self):
        return self.size

    def put(self, key, val):
        if self.root:
            self._put(key, val, self.root)
        else:
            self.root = TreeNode(key, val)
            self.size += 1

    def _put(self, key, val, currentNode):
        if key < currentNode.key:
            if currentNode.hasLeftChild():
                self._put(key, val, currentNode.leftChild)
            else:
                currentNode.leftChild = TreeNode(key, val, parent=currentNode)
                self.size += 1
        elif key > currentNode.key:
            if currentNode.hasRightChild():
                self._put(key, val, currentNode.rightChild)
            else:
                currentNode.rightChild = TreeNode(key, val, parent=currentNode)
                self.size += 1
        else:
            currentNode.payload = val

    def __setitem__(self, k, v):
        self.put(k, v)

    def get(self, key):
        if self.root:
            res = self._get(key, self.root)
            if res:
                return res.payload
            return None
        return None

    def _get(self, key, currentNode):
        if not currentNode:
            return None
        elif currentNode.key == key:
            return currentNode
        elif key < currentNode.key:
            return self._get(key, currentNode.leftChild)
        else:
            return self._get(key, currentNode.rightChild)

    def __getitem__(self, key):
        return self.get(key)

    def inorder(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node:
            self._inorder(node.leftChild, result)
            result.append((node.key, node.payload))
            self._inorder(node.rightChild, result)


def has_no_duplicates(tree):
    seen = set()

    def check(node):
        if node is None:
            return True
        if node.key in seen:
            return False
        seen.add(node.key)
        return check(node.leftChild) and check(node.rightChild)

    return check(tree.root)


bst = BinarySearchTree()
bst[5] = "яблоко"
bst[3] = "груша"
bst[7] = "слива"
bst[3] = "персик"
bst[5] = "вишня"

print("Обновленное дерево (inorder):", bst.inorder())
print("Размер дерева:", len(bst))
print("Значение по ключу 3:", bst[3])
print("Значение по ключу 5:", bst[5])
print("Нет дубликатов (has_no_duplicates):", has_no_duplicates(bst))

dup_bst = BinarySearchTree()
dup_bst.root = TreeNode(5, "первый")
dup_bst.root.leftChild = TreeNode(3, "левый", parent=dup_bst.root)
dup_bst.root.rightChild = TreeNode(5, "дубликат", parent=dup_bst.root)
dup_bst.size = 3

print("\nДерево с искусственным дубликатом (inorder):", dup_bst.inorder())
print("Нет дубликатов (has_no_duplicates):", has_no_duplicates(dup_bst))
