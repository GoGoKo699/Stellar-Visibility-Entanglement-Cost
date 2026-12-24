"""Finite checks for the zero-visibility precision calculation."""

import unittest
from math import ceil, cos, exp, floor, pi, sin, sqrt

import numpy as np
from numpy.testing import assert_allclose

from test_receiver import clock, invert, spectral_grid
from test_thermal import TOL, block_law


def scaled_risk(slots, epsilon, lam, kappa):
    """Sum the actual clipped and inverted risk at zero visibility."""
    n = slots * epsilon
    m = floor(lam / epsilon)
    blocks = slots // m
    k = ceil(kappa * sqrt(n))
    law = block_law(epsilon, 0., m)
    mass = np.array([1.])
    for _ in range(blocks):
        mass = np.convolve(mass, law)

    # Reflection of a phase permutes bins with the same cosine.
    means = np.arange(-blocks, blocks + 1) / blocks
    bins = mass @ spectral_grid(means, k)
    assert_allclose(bins.sum(), 1, atol=TOL, rtol=0)
    estimate = invert(np.cos(2 * pi * np.arange(k + 1) / (k + 1)), epsilon, m)
    return n * (bins @ estimate**2)


class PrecisionTests(unittest.TestCase):
    def test_higher_moments_and_central_risk(self):
        # Sum the Fourier amplitudes directly, including negative and off-grid phases.
        for q in (3, 4, 7, 12, 43, 128):
            alpha = pi / q
            b = 2 * sin(alpha)**2 / q
            phi = 2 * alpha * np.arange(q)
            for theta in (-2.3, 0., pi / q, .47, pi / 2, pi):
                with self.subTest(q=q, theta=theta):
                    kernel = np.exp(1j * np.outer(theta - phi, np.arange(q - 1)))
                    law = abs((kernel * clock(q - 1)).sum(axis=1))**2 / q
                    second = law @ np.exp(2j * phi)
                    expected = np.exp(2j * theta) * (
                        cos(2 * alpha) + b * (1 + np.exp(-1j * q * theta))
                    )
                    assert_allclose(second, expected, atol=TOL, rtol=0)

                    fourth = law @ abs(np.exp(1j * phi) - np.exp(1j * theta))**4
                    main = 6 - 8 * cos(alpha) + 2 * cos(2 * alpha)
                    remainder = 2 * b * (1 + cos(q * theta))
                    self.assertAlmostEqual(fourth, main + remainder, delta=TOL)
                    self.assertLessEqual(abs(fourth - main), 8 * pi**2 / q**3 + TOL)

        # Each row gives slots, brightness, block factor, clock factor and
        # finite scaled risk rounded to six decimal places.
        cases = (
            (4096 * 256, 1 / 256, 1., 1., 71.213832),
            (2025 * 255, 1 / 255, .5, 2., 27.339005),
            (2915 * 257, 1 / 257, .75, 1.5, 36.209563),
        )
        for slots, epsilon, lam, kappa, reference in cases:
            with self.subTest(slots=slots, lam=lam, kappa=kappa):
                observed = scaled_risk(slots, epsilon, lam, kappa)
                limit = exp(lam) + (pi * exp(lam) / (kappa * lam))**2
                self.assertAlmostEqual(observed, reference, delta=5e-7)
                self.assertLess(abs(observed / limit - 1), .06)
