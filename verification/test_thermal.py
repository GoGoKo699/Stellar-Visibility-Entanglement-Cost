"""Finite optical calculations for the model, receiver and converse."""

import unittest
from math import sqrt

import numpy as np
from numpy.testing import assert_allclose

TOL = 1e-12


def sector(plus, minus, dimension):
    """Apply normalized creation operators to the joint vacuum."""
    ket = np.zeros((dimension, dimension))
    ket[0, 0] = 1
    ladder = np.sqrt(np.arange(1, dimension))
    for sign, count in ((1, plus), (-1, minus)):
        for level in range(1, count + 1):
            raised = np.zeros_like(ket)
            raised[1:, :] += ladder[:, None] * ket[:-1, :]
            raised[:, 1:] += sign * ladder * ket[:, :-1]
            ket = raised / sqrt(2 * level)
    return ket


def source(epsilon, z, cutoff):
    """Sum complete number sectors and leave the tail out without rescaling."""
    d = cutoff + 1
    a, b = epsilon * (1 + z) / 2, epsilon * (1 - z) / 2
    rho = np.zeros((d, d, d, d), complex)
    for total in range(d):
        for p in range(total + 1):
            q = total - p
            ket = sector(p, q, d)
            weight = a**p * b**q / ((1 + a)**(p + 1) * (1 + b)**(q + 1))
            rho += weight * np.einsum("ij,kl->ijkl", ket, ket)
    return rho


def transpose_b(rho):
    """Transpose each Bob matrix block in the local number basis."""
    d = rho.shape[0]
    return np.block([[rho[i, :, k, :].T for k in range(d)] for i in range(d)])


def trace_norm(matrix):
    return np.linalg.svd(matrix, compute_uv=False).sum()


def block_law(epsilon, v, m):
    """Return probabilities in score order -1, 0, +1."""
    means = epsilon * (1 + np.array([-v, v])) / 2
    vacuum = np.exp(-m * np.log1p(means).sum())
    minus, plus = m * vacuum * means / (1 + means)
    return np.array([minus, 1 - minus - plus, plus])


def response(epsilon, v, m):
    extra = epsilon + epsilon**2 * (1 - v**2) / 4
    return m * epsilon * v * np.exp(-(m + 1) * np.log1p(extra))


class OpticalTests(unittest.TestCase):
    def test_signed_block(self):
        for epsilon, v, m in ((.2, .75, 4), (.1, -.5, 10), (.04, 1., 25),
                              (.04, -1., 25), (.03, 0., 33)):
            rho = source(epsilon, v, 3)
            one = rho.reshape(16, 16)[np.ix_([1, 4], [1, 4])]
            beams = np.array([[1, -1], [1, 1]]) / sqrt(2)
            observed = m * rho[0, 0, 0, 0]**(m - 1) * (beams @ one @ beams.T)
            law = block_law(epsilon, v, m)
            assert_allclose(observed, np.diag(law[[0, 2]]), atol=TOL, rtol=0)
            self.assertAlmostEqual(law[2] - law[0], response(epsilon, v, m), delta=TOL)

    def test_transposed_low_sectors(self):
        for z in (.4, .6 + .8j, 1.7 - 2j):
            t = .03
            a, b = t * (1 + z), t * (1 - z)
            x, y = a / (1 + a), b / (1 + b)
            u, w = (x + y) / 2, (x - y) / 2
            expected = (sqrt(1 + 4 * abs(w)**2) + 2 * abs(u)) / abs((1 + a) * (1 + b))
            pt = transpose_b(source(2 * t, z, 1))
            self.assertAlmostEqual(trace_norm(pt), expected, delta=TOL)

    def test_transposed_fock_sum(self):
        cutoff = 8
        for z in (.6, .6 + .8j):
            for epsilon in (.02, .01, .005):
                rho = source(epsilon, z, cutoff)
                pt = transpose_b(rho)
                # Independent index permutation including complex entries.
                assert_allclose(pt, rho.swapaxes(1, 3).reshape(pt.shape), atol=TOL, rtol=0)
                a, b = epsilon * (1 + z) / 2, epsilon * (1 - z) / 2
                r = max(abs(a / (1 + a)), abs(b / (1 + b)))
                k = cutoff + 1
                ratio = r * ((k + 2) / (k + 1))**2
                self.assertLess(ratio, 1)
                tail = (k + 1)**2 * r**k / ((1 - ratio) * abs((1 + a) * (1 + b)))
                self.assertLess(tail, TOL)
                norm = trace_norm(pt)
                if z.imag:
                    self.assertAlmostEqual((norm - 1) / epsilon**2, .32, delta=.005)
                else:
                    self.assertAlmostEqual(norm, 1, delta=TOL)


def signed_swap(counts):
    """Restrict the site exchange to exactly one photon in total."""
    d = len(counts)
    op = np.zeros((d * d, d * d))
    for a, b in np.ndindex(d, d):
        if counts[a] + counts[b] == 1:
            op[b * d + a, a * d + b] = 1
    return op


class CompressionTests(unittest.TestCase):
    def test_local_channels(self):
        # Two temporal modes ordered as 00, 10, 01, 20, 11, 02.
        keep = np.eye(4, 6)
        keep[-1] = 0
        kraus = [keep] + [np.outer(np.eye(4)[3], np.eye(6)[j]) for j in range(3, 6)]
        assert_allclose(sum(k.T @ k for k in kraus), np.eye(6), atol=TOL, rtol=0)
        low = np.array([1, 2j, -3, 0, 0, 0]) / sqrt(14)
        mixed = np.outer(low, low.conj()) / 2 + np.diag([0, 0, 0, .1, .2, .2])
        compressed = sum(k @ mixed @ k.T for k in kraus)
        expected = mixed[:4, :4].copy()
        expected[3, 3] = .5
        assert_allclose(compressed, expected, atol=TOL, rtol=0)

        # Pull the measurement back to the original bipartite Hilbert space.
        # Matrix equality covers input coherences and extensions by a reference.
        joint = [np.kron(a, b) for a in kraus for b in kraus]
        original = signed_swap([0, 1, 1, 2, 2, 2])
        small = signed_swap([0, 1, 1, 2])
        for obs, target in ((small, original), (small @ small, original @ original)):
            assert_allclose(sum(k.T @ obs @ k for k in joint), target, atol=TOL, rtol=0)
