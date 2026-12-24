# Finite checks of the visibility receiver

Run these commands from the repository root with Python 3.10 or newer in a fresh virtual environment.

```sh
python -m pip install -r verification/requirements.txt
python -m unittest discover -s verification -v
python verification/test_receiver.py
```

The second command runs nine tests. The last command prints the finite risk table. The calculations use double precision. Probability and matrix identities use an absolute tolerance of 1e-12. The final table entry is checked to half a unit in its last displayed decimal place. The scaled diagnostics have separate tolerances below.

## What the tests measure

- [The optical model](../science/model.md) supplies the normal mode occupations. The optical tests apply normalized creation operators to the joint vacuum, rotate the one-photon matrix back to the two beam outputs and check both signed probabilities. Only vacuum and one-photon entries contribute to these probabilities. The calculation retains their original thermal weights.
- [The receiver](../science/receiver.md) compresses each site. In a two-slot example, three distinct local occupations map to overflow. A complex vacuum and single-photon superposition checks coherence. Pulling back the signed swap and its square through the channel checks both operator identities on the entire finite input space.
- [The resource analysis](../science/resources.md) counts coherent communication. The tests calculate each corrected Bell branch as a linear map, then use ideal transport to check a two-address controlled operation against its matrix. The input includes a superposition of controls, dummy bits, labels and overflow symbols. The scratch register must return to vacuum. This checks the ideal operations separately and leaves hardware costs to the analysis.
- [The converse](../science/converse.md) uses a partial transpose. The tests transpose Bob's matrix blocks directly, compare with a tensor index permutation and check the singular values against the low-sector formula. For the longer sum, total photon counts through eight leave a trace norm tail below 1e-12 by the sector bound. For real visibility 0.6 the computed norm agrees with one. At complex argument 0.6 + 0.8i the excess divided by squared brightness lies within 0.005 of 0.32 for brightnesses 0.02, 0.01 and 0.005. This last tolerance allows finite-brightness corrections and serves as a numerical regression check.
- The clock test evolves the full walk on selected score patterns. It compares the measured histogram with the mixture of the two eigenphase histograms, checks the complex first Fourier moment and verifies the conditional squared-error bound. It includes both extreme scores and the all-zero pattern.
- [The precision calculation](../science/precision.md) uses a second Fourier moment and a fourth moment of chord distance. A direct sum over Fourier amplitudes checks both identities, including the wraparound contribution. At zero visibility the test computes scaled risk for three block and clock choices using at most 4,096 blocks. Each result agrees with its recorded value to six decimal places and lies within 6% of its predicted limit. This percentage describes only those three exposures.

## Finite risk

For each exposure the program convolves the three block probabilities over all complete blocks. It sums over every resulting score and every Fourier bin, clips the cosine to the physical range, inverts the response by bisection and averages the squared visibility error. This calculation includes the zero scores from vacuum and multiple photons. It uses no sampling. The first exposure leaves eight slots unused.

The table gives the largest mean squared error among nine equally spaced visibilities from −1 to 1, including both endpoints.

| Slots | Brightness | Expected photons | Largest error on grid |
| ---: | ---: | ---: | ---: |
| 400 | 0.07 | 28 | 0.96622589 |
| 1,568 | 1/32 | 49 | 0.53147541 |
| 2,048 | 1/32 | 64 | 0.60323198 |
| 16,384 | 1/64 | 256 | 0.25512674 |
| 262,144 | 1/256 | 1,024 | 0.06485897 |

An even number of Fourier bins permits a half-turn of the grid, giving equal risk at opposite visibilities. Odd grids can break that symmetry. Grid changes can also make the finite risk increase between adjacent examples. These checks leave the continuum of visibilities, infinite-dimensional limit and asymptotic lower bound to the proofs.

## Background

The optical description follows [Tsang](https://arxiv.org/abs/1108.1829). The communication check uses [Bennett and colleagues' teleportation protocol](https://doi.org/10.1103/PhysRevLett.70.1895). The walk draws on [Brassard and colleagues' amplitude estimation](https://arxiv.org/abs/quant-ph/0005055). The [single-photon telescope](https://github.com/GoGoKo699/Quantum-Telescope-Entanglement-Cost) and [bounded amplitude estimation](https://github.com/GoGoKo699/Bounded-Unbiased-Amplitude-Estimation) projects provide related sign and clock constructions.
