import unittest

import torch

from model import QNetwork


class NetworkTests(unittest.TestCase):
    def test_one_value_per_action(self):
        values = QNetwork(37, 4, 0)(torch.zeros(2, 37))
        self.assertEqual(tuple(values.shape), (2, 4))
