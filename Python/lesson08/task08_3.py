from unittest import TestCase
from task08 import *

class TestMergeSort(TestCase):
    def test_merge_sort_empty(self):
        arr = []
        res = MergeSort(arr)
        self.assertEqual(arr, res)

    def test_merge_sort_one_el(self):
        arr = [4]
        res = MergeSort(arr)
        self.assertEqual(arr, res)

    def test_merge_sort(self):
        arr = [7, 5, 6, 4, 3, 1, 2]
        res = MergeSort(arr)
        self.assertEqual([1, 2, 3, 4, 5, 6, 7], res)

    def test_merge_sort_small(self):
        arr = [3, 1, 2]
        res = MergeSort(arr)
        self.assertEqual([1, 2, 3], res)