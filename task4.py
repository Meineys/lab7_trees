class LimitedBinaryHeap:
    def __init__(self, max_size):
        self.heapList = [0]
        self.currentSize = 0
        self.maxSize = max_size

    def percUp(self, i):
        while i // 2 > 0:
            if self.heapList[i] < self.heapList[i // 2]:
                self.heapList[i // 2], self.heapList[i] = self.heapList[i], self.heapList[i // 2]
            i = i // 2

    def percDown(self, i):
        while (i * 2) <= self.currentSize:
            mc = self.minChild(i)
            if self.heapList[i] > self.heapList[mc]:
                self.heapList[i], self.heapList[mc] = self.heapList[mc], self.heapList[i]
            i = mc

    def minChild(self, i):
        if i * 2 + 1 > self.currentSize:
            return i * 2
        else:
            if self.heapList[i * 2] < self.heapList[i * 2 + 1]:
                return i * 2
            else:
                return i * 2 + 1

    def removeMax(self):
        start_leaf = self.currentSize // 2 + 1
        max_idx = start_leaf
        for i in range(start_leaf + 1, self.currentSize + 1):
            if self.heapList[i] > self.heapList[max_idx]:
                max_idx = i

        dropped = self.heapList[max_idx]
        self.heapList[max_idx] = self.heapList[self.currentSize]
        self.currentSize -= 1
        self.heapList.pop()

        if max_idx <= self.currentSize:
            self.percUp(max_idx)
            self.percDown(max_idx)
        return dropped

    def insert(self, k):
        self.heapList.append(k)
        self.currentSize += 1
        self.percUp(self.currentSize)
        if self.currentSize > self.maxSize:
            dropped = self.removeMax()
            print(f"Куча переполнена (макс. {self.maxSize}), отброшен элемент: {dropped}")

    def delMin(self):
        if self.currentSize == 0:
            return None
        retval = self.heapList[1]
        self.heapList[1] = self.heapList[self.currentSize]
        self.currentSize -= 1
        self.heapList.pop()
        self.percDown(1)
        return retval

    def getElements(self):
        return self.heapList[1:]


heap = LimitedBinaryHeap(max_size=4)
data = [14, 9, 21, 5, 11, 3, 18]

print("Добавляем элементы в кучу с ограничением размера = 4:")
for x in data:
    print(f"Вставка {x}:")
    heap.insert(x)
    print("  Текущая куча:", heap.getElements())

print("\nИзвлечение элементов по приоритету (min-heap):")
while heap.currentSize > 0:
    print(heap.delMin(), end=" ")
print()
