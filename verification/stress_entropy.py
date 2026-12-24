"""NumPy checks of the one-way Fisher information and entropy bounds.

Run with OPENBLAS_NUM_THREADS=1 python verification/stress_entropy.py.
See science/entropy-bound.md for the analytical bound.
"""
from collections import defaultdict
import numpy as np

SEED = 851107
rng = np.random.default_rng(SEED)
counts = defaultdict(int)
stats = defaultdict(float)
ln2 = np.log(2.0)

def maxval(key, x):
    stats[key] = max(stats[key], float(x))

def close(key, a, b, scale=1, tol=1e-9):
    error = np.max(np.abs(np.asarray(a) - b)) / scale
    maxval(key, error)
    assert error < tol, (key, error, a, b)

def bounded(key, a, b, scale=1):
    assert np.isfinite(a) and np.isfinite(b)
    maxval(key, (a-b)/scale)
    assert a <= b + 2e-10*scale, (key, a, b)

def haar(n, k=None):
    size = (n, n if k is None else k)
    q, r = np.linalg.qr(rng.normal(size=size) + 1j*rng.normal(size=size))
    d = np.diag(r)
    return q*(d/np.abs(d))[None, :]

def spectrum(rank, decades, total):
    z = rng.uniform(0, decades, rank)
    if rank >= 2:
        z[0], z[-1] = 0., decades
    x = 10.**(-z)
    return x*total/x.sum()

def H(p):
    z = p[p > 0]
    return -np.sum(z*np.log2(z))

def raw_check(m, a, alpha, b, beta, g):
    # Build a raw two-sector state before measuring Bob, with a common
    # output register and independent complex rotations of both ranges.
    # a and b are full parent and supported child eigenvector matrices.
    d = max(len(alpha), len(beta))
    X = (haar(d, len(alpha))*np.sqrt(alpha)) @ a.conj().T
    Y = (haar(d, len(beta))*np.sqrt(beta)) @ b.conj().T
    S = np.kron(np.eye(m)/m, X@X.conj().T)
    T = Y @ Y.conj().T
    D = np.hstack([yj@X.conj().T for yj in np.split(Y, m, axis=1)])/np.sqrt(m)
    rho = np.block([[T, 0*D], [0*D.conj().T, S]])
    drho = np.block([[0*T, D], [D.conj().T, 0*S]])
    z = np.trace(rho).real
    rho, drho = rho/z, drho/z
    bounded('raw positivity defect', -np.linalg.eigvalsh(rho+drho)[0], 0.)
    p, vec = np.linalg.eigh(rho)
    v = vec.conj().T@drho@vec
    den = p[:, None]+p[None, :]
    # Exclude the joint kernel, where roundoff dominates.
    supported = den > 5e-14
    qfi = 2*np.sum(abs(v[supported])**2/den[supported])
    close('raw normalized QFI error', qfi, 4*g/z)
    counts['direct QFI comparisons'] += 1

def edge(m, a, alpha, b, beta, raw):
    # b[x*n+a,b] uses site x first and all other tensor factors second.
    n = len(alpha)
    w, parent = beta.sum(), alpha.sum()
    L = np.log2(m)
    C = np.stack([np.sqrt(beta)[:,None]*(a.conj().T@bx).T
                  for bx in np.split(b, m, axis=0)])
    gamma = alpha[None,:]/(m*beta[:,None])
    g = np.sum((gamma/(1+gamma))*abs(C)**2)
    close('C normalization error', np.sum(abs(C)**2), w, w)
    bounded('parent budget excess', np.sum(gamma*abs(C)**2), parent, parent)
    if raw:
        raw_check(m, a, alpha, b, beta, g)

    # Direct cq relative entropy using the conditional states.
    spec = np.concatenate([np.linalg.eigvalsh(cx@cx.conj().T) for cx in C])
    D = w*(L + H(beta/w) - H(spec/w))
    D_ns = inverse = integrated = 0.
    svds = []
    for cx in C:
        u, sigma, vh = np.linalg.svd(cx, full_matrices=False)
        lam = sigma**2
        zeta = m*lam[None, :]/beta[:, None]
        mu = abs(u)**2*lam[None, :]
        positive = zeta > 0
        D_ns += np.sum(mu[positive]*np.log2(zeta[positive]))
        inverse += np.sum(mu[positive]/zeta[positive])
        # Exact integral of [zeta/(zeta+2^s)]^2 over s in [0, log2 m].
        antider = (np.log1p(zeta)-np.log1p(zeta/m)
                   -zeta/(1+zeta)+zeta/(m+zeta))/ln2
        integrated += np.sum(mu*antider)
        svds.append((u, sigma, vh))
    close('Nussbaum-Szkola D error', D_ns, D, w)
    bounded('inverse moment excess', inverse, w, w)
    bounded('integrated kept excess', integrated, D+w, w)
    bounded('integrated edge excess', g*L,
            16/25*(D+w)+(L/25+12/(25*ln2))*parent, w+parent)

    for s in L*np.array([0., .143, .5, .873, 1.]):
        t = 2.**s*beta[:,None]/m
        residual = []
        kept = []
        for cx, (u, sigma, vh) in zip(C, svds):
            lam = sigma[None,:]**2
            e = (np.sqrt(t)*sigma[None,:]/(t+lam))*u
            close('Sylvester residual', t*e+e*lam, np.sqrt(t)*u*sigma, w)
            op = np.linalg.norm(e, ord=2)
            maxval('largest E operator norm', op)
            bounded('operator norm excess over 0.5', op, .5)
            bad = (np.sqrt(t)*e)@vh
            good = (u*(sigma[None,:]*lam/(lam+t)))@vh
            close('split reconstruction error', cx, bad+good, np.sqrt(w))
            residual.append(bad)
            kept.append(good)
            counts['Sylvester checks'] += 1
        residual, kept = np.stack(residual), np.stack(kept)
        energy = np.sum(gamma*abs(residual)**2)
        bound = parent*2.**s/(4*m)
        maxval('largest residual/bound ratio', energy/bound)
        bounded('weighted residual excess', energy, bound, parent)
        x, y = .8*kept, .2*C+.8*residual
        lhs = (gamma/(1+gamma))*abs(C)**2
        rhs = abs(x)**2+gamma*abs(y)**2
        bounded('weighted CS entry excess', np.max(lhs-rhs), 0., w+parent)
        K = np.sum(abs(kept)**2)
        bound = .64*K+(.2+.4*np.sqrt(2.**s/m))**2*parent
        bounded('pointwise edge excess', g, bound, w+parent)
        counts['weighted CS and residual checks'] += 1
    counts['edges'] += 1
    return D

def trial(m, t, j):
    n = m**(t-1)
    r = [m*n, 1, max(2,n//2), rng.integers(2, m*n+1)][j%4]
    decades = [3., 4., 10., 12., 6.][j%5]
    beta = spectrum(r, decades, 10.**rng.uniform(-1,1))
    w = beta.sum()
    B = haar(m*n, r)
    for attempt in range(100):
        F = np.array([[1.]])
        for _ in range(t):
            F = np.kron(F, haar(m))
        b = F.conj().T@B
        p = (abs(b)**2@beta)/w
        if H(p) >= t*(np.log2(m)-1):
            break
    else:
        raise AssertionError("No acceptable product basis")
    total_D = 0.
    for i in range(t):
        bi = np.moveaxis(b.reshape((m,)*t+(r,)), i, 0).reshape(m*n,r)
        a = haar(n)
        nr = n if j%3 else max(1,n//2)
        alpha = np.zeros(n)
        alpha[:nr] = spectrum(nr, decades, 10.**rng.uniform(-1,1))
        parent = (a*alpha)@a.conj().T
        marginal = sum((bx*beta)@bx.conj().T for bx in np.split(bi,m,axis=0))
        comm = np.linalg.norm(parent@marginal-marginal@parent)/(w*alpha.sum())
        maxval('largest normalized commutator', comm)
        counts['noncommuting edges'] += int(comm > 1e-8)
        raw = decades <= 6 and (m+1)*max(n,r) <= 170
        total_D += edge(m,a,alpha,bi,beta,raw)
    bounded('SSA budget excess', total_D, w*(t*np.log2(m)-H(p)+H(beta/w)), w)
    bounded('entropy budget excess', total_D, w*(t+H(beta/w)), w)
    counts['child states'] += 1

def negative_control():
    # A hard row-dependent cutoff does not preserve Bessel per column.
    # These two amplitude matrices define a physical purification.
    m = 2
    beta = np.array([1.02, 1.06])
    t = beta/m
    lam = np.array([.50,.52])
    u = np.array([[1., -1.],[1.,1.]])/np.sqrt(2)
    plain = u*np.sqrt(lam)
    mask = lam[None,:] < t[:,None]
    discarded = plain*mask
    _, _, vh = np.linalg.svd(discarded)
    c0 = plain@vh.T
    rest = np.diag(beta)-c0@c0.T
    c1 = np.linalg.cholesky(rest)
    close('physical counterexample error', c0@c0.T+c1@c1.T, np.diag(beta))
    energy = np.sum(abs((discarded@vh.T)[:,0])**2)
    assert energy > max(t)*1.1
    print(f'NEGATIVE CONTROL: hard cutoff column energy {energy:.9f} > invalid bound {max(t):.9f}')

if __name__ == '__main__':
    for m,t in [(2,2),(2,3),(2,4),(3,2),(3,3),(4,2),(4,3),(5,2),(6,2),(8,2)]:
        for j in range(12):
            trial(m,t,j)
    negative_control()
    for key, value in counts.items():
        print(f'{key}: {value}')
    for key, value in stats.items():
        print(f'{key}: {value:.10g}')
    print(f'PASS (seed {SEED})')
