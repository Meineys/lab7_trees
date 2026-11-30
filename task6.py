class BinaryHeap:
    def __init__(self):
        self.heapList = [0]
        self.currentSize = 0

    def percUp(self, i):
        while i // 2 > 0:
            if self.heapList[i] < self.heapList[i // 2]:
                self.heapList[i // 2], self.heapList[i] = self.heapList[i], self.heapList[i // 2]
            i = i // 2

    def insert(self, k):
        self.heapList.append(k)
        self.currentSize += 1
        self.percUp(self.currentSize)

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

    def delMin(self):
        if self.currentSize == 0:
            return None
        retval = self.heapList[1]
        self.heapList[1] = self.heapList[self.currentSize]
        self.currentSize -= 1
        self.heapList.pop()
        self.percDown(1)
        return retval

    def buildHeap(self, alist):
        i = len(alist) // 2
        self.currentSize = len(alist)
        self.heapList = [0] + alist[:]
        while i > 0:
            self.percDown(i)
            i -= 1


class PriorityQueue:
    def __init__(self):
        self.heap = BinaryHeap()

    def enqueue(self, item):
        self.heap.insert(item)

    def dequeue(self):
        return self.heap.delMin()

    def is_empty(self):
        return self.heap.currentSize == 0

    def size(self):
        return self.heap.currentSize


pq = PriorityQueue()
tasks = [
    (3, "Проверить почту"),
    (1, "Исправить критический баг"),
    (4, "Обновить документацию"),
    (2, "Подготовить отчёт"),
    (1, "Перезапустить сервер"),
]

print("Добавление задач в очередь с приоритетом (меньшее число = выше приоритет):")
for task in tasks:
    pq.enqueue(task)
    print(f"  enqueue: {task}")

print("\nИзвлечение задач из очереди (dequeue):")
while not pq.is_empty():
    priority, name = pq.dequeue()
    print(f"  Приоритет {priority}: {name}")
