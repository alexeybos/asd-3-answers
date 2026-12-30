from unittest import TestCase
from task10 import *

class TestKsort(TestCase):
    def test_index(self):
        ksort_obj: ksort = ksort()
        self.assertEqual(0, ksort_obj.index("a00"))
        self.assertEqual(793, ksort_obj.index("h93"))
        self.assertEqual(111, ksort_obj.index("b11"))
        self.assertEqual(317, ksort_obj.index("d17"))
        self.assertEqual(-1, ksort_obj.index("k00"))
        self.assertEqual(-1, ksort_obj.index("0k0"))

    def test_add(self):
        ksort_obj: ksort = ksort()
        self.assertTrue(ksort_obj.add("a00"))
        self.assertTrue(ksort_obj.add("h93"))
        self.assertTrue(ksort_obj.add("b11"))
        self.assertTrue(ksort_obj.add("d17"))
        self.assertFalse(ksort_obj.add("k00"))
        self.assertFalse(ksort_obj.add("0k0"))
        self.assertTrue(ksort_obj.add("h99"))
        self.assertEqual("a00", ksort_obj.items[0])
        self.assertEqual("h93", ksort_obj.items[793])
        self.assertEqual("b11", ksort_obj.items[111])
        self.assertEqual("d17", ksort_obj.items[317])
        self.assertEqual("h99", ksort_obj.items[799])
        self.assertIsNone(ksort_obj.items[1])
        self.assertIsNone(ksort_obj.items[4])