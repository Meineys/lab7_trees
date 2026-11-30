class Stack:
    def __init__(self):
        self.items = []

    def isEmpty(self):
        return self.items == []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        return self.items.pop()


class BinaryTree:
    def __init__(self, rootObj):
        self.key = rootObj
        self.leftChild = None
        self.rightChild = None

    def insertLeft(self, newNode):
        if self.leftChild is None:
            self.leftChild = BinaryTree(newNode)
        else:
            t = BinaryTree(newNode)
            t.leftChild = self.leftChild
            self.leftChild = t

    def insertRight(self, newNode):
        if self.rightChild is None:
            self.rightChild = BinaryTree(newNode)
        else:
            t = BinaryTree(newNode)
            t.rightChild = self.rightChild
            self.rightChild = t

    def getRightChild(self):
        return self.rightChild

    def getLeftChild(self):
        return self.leftChild

    def setRootVal(self, obj):
        self.key = obj

    def getRootVal(self):
        return self.key


def tokenize(fpexp):
    fpexp = fpexp.lower().replace("(", " ( ").replace(")", " ) ")
    return fpexp.split()


def buildParseTree(fpexp):
    fplist = tokenize(fpexp)
    pStack = Stack()
    eTree = BinaryTree("")
    pStack.push(eTree)
    currentTree = eTree

    for i in fplist:
        if i == "(":
            currentTree.insertLeft("")
            pStack.push(currentTree)
            currentTree = currentTree.getLeftChild()
        elif i == "не":
            currentTree = pStack.pop()
            currentTree.setRootVal(i)
            pStack.push(currentTree)
            currentTree = currentTree.getLeftChild()
        elif i in ["и", "или"]:
            currentTree.setRootVal(i)
            currentTree.insertRight("")
            pStack.push(currentTree)
            currentTree = currentTree.getRightChild()
        elif i in ["истина", "ложь"]:
            currentTree.setRootVal(i)
            currentTree = pStack.pop()
        elif i == ")":
            currentTree = pStack.pop()
        else:
            raise ValueError("Неизвестный токен: " + i)

    return eTree


def evaluate(parseTree):
    leftC = parseTree.getLeftChild()
    rightC = parseTree.getRightChild()
    val = parseTree.getRootVal()

    if val == "не":
        return not evaluate(leftC)
    elif val == "и":
        return evaluate(leftC) and evaluate(rightC)
    elif val == "или":
        return evaluate(leftC) or evaluate(rightC)
    elif val == "истина":
        return True
    elif val == "ложь":
        return False
    else:
        raise ValueError("Неизвестное значение узла: " + str(val))


def printexp(tree):
    if tree is None:
        return ""
    val = tree.getRootVal()
    if val == "не":
        return "(не " + printexp(tree.getLeftChild()) + ")"
    if tree.getLeftChild() is not None and tree.getRightChild() is not None:
        return "(" + printexp(tree.getLeftChild()) + " " + str(val) + " " + printexp(tree.getRightChild()) + ")"
    return str(val)


expressions = [
    "(истина и ложь)",
    "(не ложь)",
    "((не истина) или (истина и (не ложь)))",
    "(не (истина и (ложь или истина)))",
]

for expr in expressions:
    pt = buildParseTree(expr)
    res = "истина" if evaluate(pt) else "ложь"
    print("Исходное выражение:", expr)
    print("Восстановлено (printexp):", printexp(pt))
    print("Результат (evaluate):", res)
    print()
