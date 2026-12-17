from unittest import TestCase
from task01 import *

class Test(TestCase):
    def test_sel_sort_empty_arr(self):
        arr: list[int] = []
        SelectionSortStep(arr, 5)
        self.assertEqual(len(arr), 0)

    def test_sel_sort_small_arr(self):
        arr: list[int] = [1, 2, 3]
        SelectionSortStep(arr, 5)
        self.assertEqual(arr, [1, 2, 3])

    def test_sel_sort(self):
        arr: list[int] = [2, 3, 8, 4, 1]
        SelectionSortStep(arr, 1)
        self.assertEqual(arr, [2, 1, 8, 4, 3])
        SelectionSortStep(arr, 4)
        self.assertEqual(arr, [2, 1, 8, 4, 3])
        SelectionSortStep(arr, 2)
        self.assertEqual(arr, [2, 1, 3, 4, 8])
        SelectionSortStep(arr, 3)
        self.assertEqual(arr, [2, 1, 3, 4, 8])

    def test_bubble_sort_empty(self):
        arr: list[int] = []
        self.assertTrue(BubbleSortStep(arr))
        self.assertEqual(len(arr), 0)

    def test_bubble_sort_one_el(self):
        arr: list[int] = [2]
        self.assertTrue(BubbleSortStep(arr))
        self.assertEqual(arr, [2])

    def test_bubble_sort(self):
        arr: list[int] = [2, 3, 8, 4, 1]
        self.assertFalse(BubbleSortStep(arr))
        self.assertEqual(arr, [2, 3, 4, 1, 8])

    def test_bubble_sort_sorted(self):
        arr: list[int] = [1, 2, 3, 4]
        self.assertTrue(BubbleSortStep(arr))
        self.assertEqual(arr, [1, 2, 3, 4])