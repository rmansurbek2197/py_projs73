class Heap:
    def __init__(self):
        self.heap = []

    def insert(self, value):
        self.heap.append(value)
        self.__percolate_up(len(self.heap) - 1)

    def get_min(self):
        if self.heap:
            return self.heap[0]
        return None

    def remove_min(self):
        if len(self.heap) > 1:
            min_val = self.heap[0]
            self.heap[0] = self.heap[-1]
            del self.heap[-1]
            self.__min_heapify(0)
            return min_val
        elif len(self.heap) == 1:
            min_val = self.heap[0]
            del self.heap[0]
            return min_val
        else:
            return None

    def __percolate_up(self, index):
        parent = (index - 1) // 2
        if index <= 0:
            return
        elif self.heap[parent] > self.heap[index]:
            tmp = self.heap[parent]
            self.heap[parent] = self.heap[index]
            self.heap[index] = tmp
            self.__percolate_up(parent)

    def __min_heapify(self, index):
        left = (index * 2) + 1
        right = (index * 2) + 2
        smallest = index
        if len(self.heap) > left and self.heap[smallest] > self.heap[left]:
            smallest = left
        if len(self.heap) > right and self.heap[smallest] > self.heap[right]:
            smallest = right
        if smallest != index:
            tmp = self.heap[smallest]
            self.heap[smallest] = self.heap[index]
            self.heap[index] = tmp
            self.__min_heapify(smallest)

    def get_size(self):
        return len(self.heap)

    def is_empty(self):
        return len(self.heap) == 0

    def clear(self):
        self.heap = []

def main():
    heap = Heap()
    heap.insert(9)
    heap.insert(5)
    heap.insert(3)
    heap.insert(1)
    print(heap.get_min())
    heap.remove_min()
    print(heap.get_min())
    print(heap.get_size())
    print(heap.is_empty())
    heap.clear()
    print(heap.is_empty())

if __name__ == "__main__":
    main()