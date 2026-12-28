from unittest import TestCase
from task07 import *

class TestKthOrderStatisticsStep(TestCase):
    def test1(self):
        arr = [4,3,2,1,5]
        res = KthOrderStatisticsStep(arr, 0, len(arr) -1, 1)
        self.assertEqual([0,1], res)
        res = KthOrderStatisticsStep(arr, 0, 1, 1)
        self.assertEqual([1, 1], res)

    def test2(self):
        arr = [4, 3, 2, 1, 5]
        res = KthOrderStatisticsStep(arr, 0, len(arr) - 1, 2)
        self.assertEqual([2, 2], res)
