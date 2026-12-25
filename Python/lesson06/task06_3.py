from unittest import TestCase
from task06 import *

class TestQuickSort(TestCase):
    def test_quick_sort_empty(self):
        arr = []
        QuickSortTailOptimization(arr, 0, len(arr))

    def test_quick_sort(self):
        arr = [7, 5, 6, 4, 3, 1, 2]
        QuickSortTailOptimization(arr, 0, len(arr) - 1)

        self.assertEqual([1, 2, 3, 4, 5, 6, 7], arr)

    def test_quick_sort_sorted(self):
        arr = [1, 2, 3, 4, 5, 6, 7]
        QuickSortTailOptimization(arr, 0, len(arr) - 1)

        self.assertEqual([1, 2, 3, 4, 5, 6, 7], arr)