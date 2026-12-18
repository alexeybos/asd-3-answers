from unittest import TestCase
from task02 import *

class Test(TestCase):
    def test_insertion_sort_empty(self):
        arr = []
        InsertionSortStep(arr, 1, 0)
        self.assertEqual(arr, [])

    def test_insertion_sort_out_of_index(self):
        arr = [1,6,4]
        InsertionSortStep(arr, 1, 3)
        self.assertEqual(arr, [1,6,4])

    def test_insertion_sort_big_step(self):
        arr = [1,6,4]
        InsertionSortStep(arr, 5, 0)
        self.assertEqual(arr, [1,6,4])

    def test_insertion_sort_step(self):
        arr = [1,6,5,4,3,2,7]
        InsertionSortStep(arr, 3, 1)
        self.assertEqual([1,3,5,4,6,2,7], arr)

    def test_insertion_sort(self):
        arr = [4,3,1,2]
        InsertionSortStep(arr, 1, 0)
        self.assertEqual([1,2,3,4], arr)