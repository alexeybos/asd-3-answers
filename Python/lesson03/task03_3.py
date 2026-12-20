from unittest import TestCase
from task03 import *
from task03_2 import *

class TestKnuthSequence(TestCase):
    def test_KnuthSequence(self):
        self.assertEqual([], KnuthSequence(0))
        self.assertEqual([1], KnuthSequence(2))
        self.assertEqual([1], KnuthSequence(4))
        self.assertEqual([4, 1], KnuthSequence(5))
        self.assertEqual([13,4,1], KnuthSequence(15))
        self.assertEqual([3280, 1093, 364,121,40,13,4,1], KnuthSequence(3300))

    def test_shell_sort_empty(self):
        array = []
        shell_sort(array)
        self.assertEqual([], array)

    def test_shell_sort_one(self):
        array = [4]
        shell_sort(array)
        self.assertEqual([4], array)

    def test_shell_sort_no_need_sort(self):
        array = [1,2,3,4,5]
        shell_sort(array)
        self.assertEqual([1,2,3,4,5], array)

    def test_shell_sort(self):
        array = [4,3,1,2]
        shell_sort(array)
        self.assertEqual([1,2,3,4], array)
        arr = [1, 6, 5, 4, 3, 2, 7,15,12,8,11,10,9,13,14]
        shell_sort(arr)
        self.assertEqual([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15], arr)
