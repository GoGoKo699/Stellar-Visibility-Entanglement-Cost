# Finite checks of the visibility receivers

Run these commands from the repository root with Python 3.10 or newer in a fresh virtual environment. Leave Python assertions enabled.

```sh
python -m pip install -r verification/requirements.txt
python -m unittest discover -s verification -v
python verification/test_receiver.py
python verification/capped_receiver.py
OPENBLAS_NUM_THREADS=1 python verification/stress_entropy.py
```

The test discovery command runs nine [thermal tests](#thermal-exposures). The three standalone programs print the [thermal risk table](#finite-risk), check [one-photon receivers](#one-photon-blocks) and test the [entropy bound](#matrix-and-entropy-checks), respectively. The last two programs use the promise of one photon per block and evaluate Fisher information at zero visibility. They run separately from test discovery. All calculations use double precision.

## Thermal exposures

Probability and matrix identities use an absolute tolerance of 1e-12. The final table entry is checked to half a unit in its last displayed decimal place. The scaled diagnostics have separate tolerances below.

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

## One-photon blocks

[capped_receiver.py](capped_receiver.py) checks the [one-way receiver](../science/one-way.md#exact-information-of-this-receiver) and [interactive comparison](../science/one-way.md#an-interactive-benchmark-on-the-same-input). For each choice of block count and bin count $`(L,M)`$ among $`(2,4)`$, $`(3,3)`$ and $`(4,2)`$, it tries transmission probabilities $`q=0.25,0.64,1`$ and every cap $`k`$ from zero to $`L`$. Expect 36 passing cases.

The program enumerates the unflagged paths. It checks that Bob can recover every label word and occupancy pattern from his local symbols and the padded packet, and can cancel the phase for every Hadamard outcome. It builds the unnormalized state and derivative from the sign distribution, computes the information from the eigensystem and sums over loss patterns. The total probability including overflow must equal one to 2e-12. The total information must agree to the same tolerance with

```math
F_{\mathrm{cap}}=L\frac{2q}{1+q}
\Pr\{\operatorname{Bin}(L-1,q/2)\le k-1\}.
```

For example, take two blocks, four bins, $`q=1/4`$ and space for one label. For either block, a retained photon at Alice in the other block would put one of the two interfering paths above the cap. The other block leaves room with probability $`7/8`$, giving $`(2/5)(7/8)=7/20`$ information per block. The probability of actual overflow is only $`1/64`$. The loss of information depends on survival of **both** paths.

The same program sums the Fourier distribution over sign counts for the interactive receiver. It checks normalization, the conditional cosine mean and the derivative of the mean to 2e-12. From the output probabilities and their derivatives it computes the classical Fisher information, skipping probabilities at most 1e-14. The program checks the lower bound from the clock variance and the upper bound of one per block to 1e-12.

| Blocks | Clock length | Information per block | Lower bound |
| ---: | ---: | ---: | ---: |
| 2 | 3 | 0.500000000 | 0.288400439 |
| 4 | 6 | 0.635533206 | 0.501874245 |
| 16 | 8 | 0.363305820 | 0.311738480 |
| 64 | 32 | 0.650958389 | 0.630787236 |
| 256 | 64 | 0.642310465 | 0.625228438 |

These finite examples vary the clock length independently of the block count. The asymptotic comparison chooses a clock growing faster than the square root of the block count.

## Matrix and entropy checks

[stress_entropy.py](stress_entropy.py) tests the [collective one-way bound](../science/entropy-bound.md) with seed 851107. It generates 120 label states of varying ranks and spectra. For each state it chooses a single product basis, then deletes each occupied site in turn. The script checks the entropy budget over all deletions in that basis. It tests each contribution against the [integrated matrix bound](../science/entropy-bound.md#combine-the-two-norms) with the coefficient $`a_0=1/5`$ used at Bell rate $`1/8`$.

| Diagnostic | Expected count |
| --- | ---: |
| Deletions with a normalized commutator above 1e-8 | 300 |
| Independent comparisons with the two-sector quantum Fisher information | 181 |
| Sylvester equation checks | 5,460 |
| Weighted Cauchy–Schwarz and residual checks | 1,500 |

The independent comparison diagonalizes the output on two adjacent occupancy patterns. It uses moderate spectra and small matrices, omitting eigenvalue sums at most 5e-14 to avoid numerical noise in the common kernel. After scaling by the weights specified in each check, identity errors must be below 1e-9 and inequality excesses at most 2e-10. Last digits can vary with the linear algebra library.

The line labeled `NEGATIVE CONTROL` demonstrates why the proof uses a [smooth matrix split](../science/entropy-bound.md#a-smooth-split). A row-dependent hard cutoff gives column energy about 0.661780056 against a proposed upper bound of 0.53. That violation is expected. The run should end with `PASS (seed 851107)`. Finite trials test the identities and constants. The proof controls arbitrary collective instruments and the growing-block limit.

## Background

The optical description follows [Tsang](https://arxiv.org/abs/1108.1829). The communication check uses [Bennett and colleagues' teleportation protocol](https://doi.org/10.1103/PhysRevLett.70.1895). The walk draws on [Brassard and colleagues' amplitude estimation](https://arxiv.org/abs/quant-ph/0005055). The [single-photon telescope](https://github.com/GoGoKo699/Quantum-Telescope-Entanglement-Cost) and [bounded amplitude estimation](https://github.com/GoGoKo699/Bounded-Unbiased-Amplitude-Estimation) projects provide related sign and clock constructions.
