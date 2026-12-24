"""Check exact capped compression and the return-message benchmark.

Run with Python 3.10 or later and NumPy. These small checks enumerate the
conditional paths. See science/one-way.md for the growing-block limit.
"""
from itertools import product
from math import comb, cos, pi
import numpy as np


def predicted(L, q, k):
    # The distinguished edge must have fewer than k retained spectators.
    tail = sum(comb(L - 1, j) * (q / 2)**j * (1 - q / 2)**(L - 1 - j)
               for j in range(k))
    return L * 2 * q / (1 + q) * tail


def no_loss(m, M, q, k):
    """Compute the unnormalized contribution with m unflagged sites.

    Bob receives the padded sequence and his own occupied symbols.
    Test that distinct patterns/words never collide, and that a Hadamard
    result at Alice can always be corrected from Bob's local mask.
    """
    masks = [a for a in product((0, 1), repeat=m) if sum(a) <= k]
    signs = list(product((-1, 1), repeat=m))
    outcomes = list(product((0, 1), repeat=m))
    keys = set()
    for word in product(range(1, M+1), repeat=m):
        for a in masks:
            ordered = tuple(j for j, b in zip(word, a) if b)
            packet = ordered + (1,) * (k-len(ordered))
            local = tuple(j * (1-b) for j, b in zip(word, a))
            assert len(packet) == k and all(1 <= j <= M for j in packet)
            assert (local, packet) not in keys
            keys.add((local, packet))
            for h in outcomes:
                phase = sum(t*b for t, b in zip(h, a))
                correction = sum(t for t, j in zip(h, local) if j == 0)
                assert (phase + correction) % 2 == 0
    # The preceding orthogonality permits summing identical independent
    # word blocks. The path signs are drawn with weights 2^(-m) at zero.
    vectors = np.array([[np.prod([np.sqrt(q) if b else s
                                  for b, s in zip(a, sign)]) * 2**(-m/2)
                         for a in masks] for sign in signs])
    rho = vectors.T @ vectors / 2**m
    tangent = vectors.T @ (np.array(list(map(sum, signs)))[:, None] * vectors) / 2**m
    lam, U = np.linalg.eigh(rho)
    assert lam.min() > 0
    slope = U.T @ tangent @ U
    assert np.max(abs(np.diag(tangent))) < 1e-12  # Reading the mask loses all FI.
    fi = 2 * np.sum(slope**2 / (lam[:, None] + lam[None, :]))
    overflow = sum(comb(m, j)*q**j for j in range(k+1, m+1)) / 2**m
    return rho.trace() + overflow, fi


def check_cap(L, M, q, k):
    trace = fi = 0.
    for m in range(L+1):
        weight = comb(L, m) * ((1-q)/2)**(L-m)
        tr, value = no_loss(m, M, q, k)
        trace += weight * tr
        fi += weight * value
    np.testing.assert_allclose([trace, fi], [1., predicted(L, q, k)],
                               atol=2e-12, rtol=0)
    return fi


def clock(L, K):
    """Enumerate sign counts and the clock's exact finite Fourier law."""
    Q = K+1
    j = np.arange(K)
    phi = 2*pi*np.arange(Q)/Q
    amps = np.sqrt(2/Q)*np.sin((j+1)*pi/Q)
    c = cos(pi/Q)
    p = np.zeros(Q)
    dp = np.zeros(Q)
    for nplus in range(L+1):
        score = 2*nplus-L
        x = score/L
        law = np.zeros(Q)
        for theta in [np.arccos(x), -np.arccos(x)]:
            law += abs(np.exp(1j*np.outer(theta-phi, j)) @ amps)**2/(2*Q)
        np.testing.assert_allclose([law.sum(), law @ np.cos(phi)], [1., c*x],
                                   atol=2e-12, rtol=0)
        weight = comb(L, nplus)/2**L
        p += weight * law
        dp += weight * score * law
    np.testing.assert_allclose(dp @ np.cos(phi), c, atol=2e-12, rtol=0)
    fi = np.sum(dp[p > 1e-14]**2 / p[p > 1e-14])
    lower = c*c/(c*c+pi*pi*L/Q**2)
    assert lower <= fi/L + 1e-12 and fi/L <= 1+1e-12
    return fi/L, lower


if __name__ == "__main__":
    count = 0
    for L, M in [(2, 4), (3, 3), (4, 2)]:
        for q in (.25, .64, 1.):
            for k in range(L+1):
                check_cap(L, M, q, k)
                count += 1
    print(f"PASS: {count} cap, overflow and phase correction checks")
    for L, K in [(2, 3), (4, 6), (16, 8), (64, 32), (256, 64)]:
        fi, lower = clock(L, K)
        print(f"Interactive L={L}, K={K}, FI/L={fi:.9f}, lower bound={lower:.9f}")
