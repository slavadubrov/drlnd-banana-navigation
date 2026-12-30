import unittest

import torch

from model import QNetwork


class CheckpointTests(unittest.TestCase):
    def test_saved_weights_fit_the_network(self):
        network = QNetwork(state_size=37, action_size=4, seed=7)
        network.load_state_dict(torch.load("triggerpoint.pth", weights_only=True))
        self.assertEqual(tuple(network(torch.zeros(1, 37)).shape), (1, 4))
