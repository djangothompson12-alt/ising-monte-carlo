import math, unittest
import numpy as np
from research.mask_growth_guidance import band, growth_fit_guidance
from research.mask_resolution_audit import measure


class GrowthGuidanceTests(unittest.TestCase):
    def test_bands(self):
        self.assertEqual(band(0.5)[0], "unreliable")
        self.assertEqual(band(1.5)[0], "caution")
        self.assertEqual(band(3.0)[0], "ok if sharp")
        self.assertEqual(band(3.0, 0.5)[0], "check (blurry)")
        self.assertEqual(band(5.0)[0], "ok")
        self.assertEqual(band(5.0, 1.5)[0], "check (very blurry)")
        self.assertEqual(band(math.nan)[0], "not measurable")

    def test_checkerboard_uses_brief_unit(self):
        # Squares of side w have half-height length w/4; this finite-field estimator reads about 10% high here.
        i = np.arange(256); board = ((i[:, None] // 32 + i[None, :] // 32) % 2 == 0)
        native, half = measure(board, 1, 1.0, False), measure(board, 2, 1.0, False)
        g = growth_fit_guidance(native, half, 1.0)
        self.assertAlmostEqual(g["native_pixels_per_domain"] / 8.0, 1.0, delta=0.12)
        self.assertEqual(g["growth_fit_band"], "ok")
        self.assertLess(abs(g["length_change_at_2x_percent"]), 3.0)

    def test_needs_right_rows(self):
        with self.assertRaises(ValueError):
            growth_fit_guidance(dict(factor=2, length=1.), dict(factor=2, length=1.), 1.)


if __name__ == "__main__":
    unittest.main()
