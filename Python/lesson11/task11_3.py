from unittest import TestCase
from task11 import *

class TestBinarySearch(TestCase):
    def test_binary_search_empty(self):
        bs: BinarySearch = BinarySearch([])
        bs.Step(1)
        self.assertEqual(-1, bs.GetResult())

    def test_binary_search_one(self):
        bs: BinarySearch = BinarySearch([1])
        bs.Step(1)
        self.assertEqual(1, bs.GetResult())

    def test_binary_search_big_success(self):
        bs: BinarySearch = BinarySearch([1,2,3,4,5,6,7])
        bs.Step(1)
        self.assertEqual(0, bs.GetResult())
        self.assertEqual(0, bs.Left)
        self.assertEqual(2, bs.Right)
        bs.Step(1)
        self.assertEqual(1, bs.GetResult())

    def test_binary_search_big_failed(self):
        bs: BinarySearch = BinarySearch([1,2,3,4,6,7])
        bs.Step(5)
        self.assertEqual(0, bs.GetResult())
        bs.Step(5)
        bs.Step(5)
        self.assertEqual(-1, bs.GetResult())
