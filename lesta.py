"""ЗАДАЧА №1"""

def isEven(value):
    return value & 1 == 0

# минус данного метода в том, что он работает только с целыми числами (int) в отличии от примера с %



"""ЗАДАЧА №2"""

from collections import deque

class EmptyBufferError(Exception):
    message = 'Нет элементов в буфере'

class DequeBufferFIFO:
    def __init__(self, value_type, size=None):
        self.queue = deque(maxlen=size)
        self.type = value_type

    def append(self, value):
        if isinstance(value, self.type):
            self.queue.append(value)
        else:
            raise TypeError(f'Ожидаются данные типа {self.type}')

    def pop(self):
        if not self.queue:
            raise EmptyBufferError(EmptyBufferError.message)
        return self.queue.popleft()
    
# Полная реализация циклического буфера fifo через двустроннюю очередь. Компактный читаемый код
# Операции добавления и удаления из очереди O(1) за счет двусвязности


class CircularBufferFIFO:
    def __init__(self, size):
        self.buffer = [None] * size
        self.max_size = size
        self.start = 0
        self.end = 0
        self.full = False

    def append(self, value):
        self.buffer[self.end] = value
        self.end = (self.end + 1) % self.max_size
        if self.full:
            self.start = (self.start + 1) % self.max_size
        self.full = self.end == self.start

    def pop(self):
        if not self.full and self.start == self.end:
            raise EmptyBufferError(EmptyBufferError.message)
        value = self.buffer[self.start]
        self.start = (self.start + 1) % self.max_size
        self.full = False
        return value
    
# Полная реализация циклического буфера fifo через обычный список. 
# Код занимает больше места и намного хуже чиитается. 
# Константная сложность за счет изменения элементов списка, без использования встроенных методов.



"""ЗАДАЧА №3"""

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# Алгоритм сортировки слиянием. Имеет самую низкую среднюю сложность n*log(n), 
# где log(n) - рекурсивное разделение, а n - объединение на каждом уровне суммарного количества элементов равного n.
