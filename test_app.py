import unittest
import app


class Tests(unittest.TestCase):
    def test_metrics(self):
        self.assertEqual(app.metrics("ab","xaa",3), (0.5,0.5))
        self.assertEqual(app.metrics("ab","axa",3), (1,0.5))
        self.assertEqual(app.metrics("ab","xa",1), (0,0))
        with self.assertRaises(ValueError):
            app.metrics([],[],1)
