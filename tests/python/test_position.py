import unittest
import numpy as np
from python.main import simulate


class PositionTests(unittest.TestCase):
    def test_covariance_and_reproducibility(self):
        a = simulate()
        b = simulate()
        for x, y in zip(a, b):
            np.testing.assert_array_equal(x, y)
        t, truth, z, x, P = a
        np.testing.assert_allclose(P, P.transpose(0, 2, 1), atol=1e-12)
        self.assertGreaterEqual(np.linalg.eigvalsh(P).min(), -1e-12)
        self.assertTrue(np.all(np.isfinite(x)))
        self.assertLess(np.mean((x[:, 0]-truth)**2), np.mean((z-truth)**2))
