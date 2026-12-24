"""Ideal communication, phase readout and unconditional finite risk."""

import unittest
from math import ceil, pi, sqrt

import numpy as np
from numpy.testing import assert_allclose

from test_thermal import TOL, block_law, response, signed_swap


CASES = ((400, .07), (1568, 1 / 32), (2048, 1 / 32), (16384, 1 / 64), (262144, 1 / 256))


def teleport_branches():
    """Contract one Bell resource with each of the four Bell measurement bras."""
    bell = np.eye(2) / sqrt(2)
    for x, z in np.ndindex(2, 2):
        correction = np.linalg.matrix_power(np.diag([1, -1]), z) @ np.linalg.matrix_power(
            np.array([[0, 1], [1, 0]]), x
        )
        bra = correction @ bell
        yield correction @ np.einsum("ia,ab->bi", bra.conj(), bell)


def route(state, offset):
    """Scan a two-block site, swapping the selected cell into the last axis."""
    for address in range(2):
        state[address] = state[address].swapaxes(offset + address, -1).copy()


def query(state):
    """Act on address, dummy, control, Alice's cells, Bob's cells and scratch."""
    route(state, 2)
    # After address selection the first two axes are dummy and control.
    # Ideal teleportation transports the scratch and coherent query registers.
    for address in range(2):
        active = state[address, :, 1]
        pair = np.moveaxis(active, (3 + address, -1), (-2, -1))
        for b, a in np.ndindex(4, 4):
            if a == 0 and b in (1, 2):
                tmp = pair[..., b, a].copy()
                pair[..., b, a] = pair[..., a, b]
                pair[..., a, b] = tmp
            elif not (b == 0 and a in (1, 2)):
                pair[1, ..., b, a] *= -1
    route(state, 2)


class CommunicationTests(unittest.TestCase):
    def test_corrected_bell_branches(self):
        for branch in teleport_branches():
            # Equality as linear maps also checks relative phases on references.
            assert_allclose(branch, np.eye(2) / 2, atol=TOL, rtol=0)

    def test_controlled_query(self):
        rng = np.random.default_rng(18)
        shape = (2, 2, 2, 4, 4, 4, 4, 4)
        src = rng.normal(size=shape[:-1]) + 1j * rng.normal(size=shape[:-1])
        src /= np.linalg.norm(src)
        state = np.zeros(shape, complex)
        state[..., 0] = src
        query(state)
        expected = src.copy()
        swap = signed_swap([0, 1, 1, 2])
        for address, dummy in np.ndindex(2, 2):
            oracle = swap + (-1)**dummy * (np.eye(16) - swap @ swap)
            pair = np.moveaxis(expected[address, dummy, 1], (address, address + 2), (0, 1))
            pair[...] = (oracle @ pair.reshape(16, -1)).reshape(pair.shape)
        assert_allclose(state[..., 0], expected, atol=TOL, rtol=0)
        assert_allclose(state[..., 1:], 0, atol=TOL, rtol=0)


def clock(k):
    return sqrt(2 / (k + 1)) * np.sin(pi * np.arange(1, k + 1) / (k + 1))


def spectral_grid(means, k):
    """Grid probabilities for the positive eigenphase at each possible mean."""
    phases = np.arccos(means)
    amplitudes = clock(k) * np.exp(1j * np.outer(phases, np.arange(k)))
    return abs(np.fft.fft(amplitudes, n=k + 1, axis=1))**2 / (k + 1)


def invert(grid, epsilon, m):
    high = np.ones_like(grid)
    low = -high
    bound = response(epsilon, 1., m)
    target = np.clip(grid, -bound, bound)
    for _ in range(55):
        mid = (low + high) / 2
        below = response(epsilon, mid, m) < target
        low = np.where(below, mid, low)
        high = np.where(below, high, mid)
    estimate = (low + high) / 2
    assert_allclose(response(epsilon, estimate, m), target, atol=TOL, rtol=0)
    return estimate


def risks(slots, epsilon, visibilities):
    """Average the squared error over every possible score sum and clock bin."""
    n = slots * epsilon
    m = int(1 / epsilon)
    blocks = slots // m
    k = ceil(sqrt(n))
    means = np.arange(-blocks, blocks + 1) / blocks
    positive = spectral_grid(means, k)
    # The two phases have opposite angles and identical cosine risks.
    grid_law = (positive + positive[:, -np.arange(k + 1)]) / 2
    estimates = invert(np.cos(2 * pi * np.arange(k + 1) / (k + 1)), epsilon, m)
    for v in visibilities:
        law = block_law(epsilon, v, m)
        weights = np.array([1.])
        for _ in range(blocks):
            weights = np.convolve(weights, law)
        assert_allclose(weights @ means, response(epsilon, v, m), atol=TOL, rtol=0)
        outcome = weights @ grid_law
        assert_allclose(outcome.sum(), 1, atol=TOL, rtol=0)
        yield outcome @ (estimates - v)**2


class ClockTests(unittest.TestCase):
    def test_walk_and_fourier_moments(self):
        for scores in ([1, 0, -1, 1], [-1, 0, 0], [1, 1], [-1, -1], [0, 0]):
            signs = np.ravel([[s, s] if s else [1, -1] for s in scores])
            u = np.ones(len(signs)) / sqrt(len(signs))
            walk = (2 * np.outer(u, u) - np.eye(len(u))) @ np.diag(signs)
            mean = np.mean(scores)
            for k in (2, 5, 16, 63):
                branch = u.copy()
                history = []
                for amplitude in clock(k):
                    history.append(amplitude * branch)
                    branch = walk @ branch
                p = (abs(np.fft.fft(history, n=k + 1, axis=0))**2).sum(axis=1) / (k + 1)
                angles = 2 * pi * np.arange(k + 1) / (k + 1)
                first = np.cos(pi / (k + 1))
                q = spectral_grid([mean], k)[0]
                assert_allclose(p, (q + q[-np.arange(k + 1)]) / 2, atol=TOL, rtol=0)
                assert_allclose(q @ np.exp(1j * angles), first * np.exp(1j * np.arccos(mean)),
                                atol=TOL, rtol=0)
                self.assertAlmostEqual(p.sum(), 1., delta=TOL)
                self.assertAlmostEqual(p @ np.cos(angles), mean * first, delta=TOL)
                self.assertLessEqual(p @ (np.cos(angles) - mean)**2, 2 * (1 - first) + TOL)

    def test_unconditional_risk(self):
        for slots, epsilon in CASES:
            n = slots * epsilon
            m = int(1 / epsilon)
            k = ceil(sqrt(n))
            losses = np.array(list(risks(slots, epsilon, np.linspace(-1, 1, 9))))
            slope = m * epsilon * (1 + epsilon / 2)**(-2 * m - 2)
            bound = 2 * (1 / (slots // m) + 2 * (1 - np.cos(pi / (k + 1)))) / slope**2
            # Sign reversal shifts the grid by half a period when its size is even.
            if (k + 1) % 2 == 0:
                assert_allclose(losses, losses[::-1], atol=TOL, rtol=0)
            if slots == 262144:
                self.assertAlmostEqual(losses.max(), .06485897, delta=5e-9)
            self.assertGreater(losses.min(), 0)
            self.assertLessEqual(losses.max(), bound + TOL)


if __name__ == "__main__":
    for slots, brightness in CASES:
        values = list(risks(slots, brightness, np.linspace(-1, 1, 9)))
        n = slots * brightness
        print(f"N={slots:6d}  n={n:4g}  max MSE={max(values):.8f}  n times max={n*max(values):.6f}")
