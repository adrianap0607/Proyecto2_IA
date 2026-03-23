from collections import deque
import heapq
import itertools


class FIFOQueue:
    def __init__(self):
        self._q = deque()

    def EMPTY(self) -> bool:
        return len(self._q) == 0

    def TOP(self):
        return self._q[0]

    def POP(self):
        return self._q.popleft()

    def ADD(self, item):
        self._q.append(item)
        return self


class LIFOStack:
    def __init__(self):
        self._s = []

    def EMPTY(self) -> bool:
        return len(self._s) == 0

    def TOP(self):
        return self._s[-1]

    def POP(self):
        return self._s.pop()

    def ADD(self, item):
        self._s.append(item)
        return self


class PriorityQueue:
    def __init__(self):
        self._heap = []
        self._counter = itertools.count()

    def EMPTY(self) -> bool:
        return len(self._heap) == 0

    def TOP(self):
        _, _, item = self._heap[0]
        return item

    def POP(self):
        _, _, item = heapq.heappop(self._heap)
        return item

    def ADD(self, item, priority: float):
        tie = next(self._counter)
        heapq.heappush(self._heap, (priority, tie, item))
        return self