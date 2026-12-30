from unittest import TestCase
from task12 import *

class TestGallopingSearch(TestCase):
    def test_search(self):
        sortedArr = [1,2,3,4,5,6,7,8,15,22]
        self.assertTrue(GallopingSearch(sortedArr, 8))
        self.assertTrue(GallopingSearch(sortedArr, 1))
        self.assertTrue(GallopingSearch(sortedArr, 2))
        self.assertTrue(GallopingSearch(sortedArr, 7))
        self.assertTrue(GallopingSearch(sortedArr, 4))
        self.assertFalse(GallopingSearch(sortedArr, 9))
        self.assertFalse(GallopingSearch(sortedArr, 0))
