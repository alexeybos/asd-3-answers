from unittest import TestCase
from task04 import *

class TestArrayChunk(TestCase):
    def test_chunk_empty(self):
        arr = []
        res = ArrayChunk(arr)
        self.assertEqual(0, res)
        self.assertEqual([], arr)

    def test_chunk_one_el(self):
        arr = [3]
        self.assertEqual(0, ArrayChunk(arr))
        self.assertEqual([3], arr)

    def test_chunk_already_sorted(self):
        arr = [1,2,3]
        self.assertEqual(1, ArrayChunk(arr))
        self.assertEqual([1,2,3], arr)

    def test_chunk(self):
        arr = [7,5,6,4,3,1,2]
        self.assertEqual(3, ArrayChunk(arr))
        self.assertEqual([2,1,3,4,6,5,7], arr)