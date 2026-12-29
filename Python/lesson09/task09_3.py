from unittest import TestCase
from task09 import HeapSort

class TestHeap(TestCase):
    def test_get_max_empty(self):
        heap = HeapSort([])
        
    def test_GetNextMax_empty(self):
        heap = HeapSort([])
        res: int = heap.GetNextMax()
        self.assertEqual(-1, res)

    def test_GetNextMax_only_root(self):
        a: list = [8]
        heap = HeapSort(a)
        res: int = heap.GetNextMax()
        self.assertEqual(8, res)

    def test_GetNextMax_small(self):
        a: list = [8, 10, 4]
        heap = HeapSort(a)
        res: int = heap.GetNextMax()
        self.assertEqual(10, res)

    def test_GetNextMax_big(self):
        a: list = [8, 10, 4, 11, 9, 2, 5, 7, 3, 6, 1]
        heap = HeapSort(a)
        res: int = heap.GetNextMax()
        self.assertEqual(11, res)
        self.assertEqual(10, heap.GetNextMax())
        self.assertEqual(9, heap.GetNextMax())
        self.assertEqual(8, heap.GetNextMax())
        self.assertEqual(7, heap.GetNextMax())
        self.assertEqual(6, heap.GetNextMax())
        self.assertEqual(5, heap.GetNextMax())
        self.assertEqual(4, heap.GetNextMax())
        self.assertEqual(3, heap.GetNextMax())
        self.assertEqual(2, heap.GetNextMax())
        self.assertEqual(1, heap.GetNextMax())
        self.assertEqual(-1, heap.GetNextMax())