# Stellar Visibility Entanglement Cost

**How much entanglement do two distant telescopes need to measure one interference fringe?** With sufficiently faint thermal light, the Bell-pair cost grows with the **square root** of the expected photon count times a logarithmic brightness factor. The telescopes can approach the precision of bringing both beams together to within any fixed percentage.

The signed visibility is the normalized mean difference between the two outputs of a balanced beam splitter. Neither telescope sees that difference alone. The receiver stores the light locally and uses Bell pairs to compare time blocks in superposition.

## What changes if only Alice sends messages?

For a direct comparison, promise one photon per block with an independent hidden bin and a sign of common mean $`v`$. In $`L`$ blocks with $`L`$ bins each, a total of $`\lfloor L\log_2 L/8\rfloor`$ Bell pairs gives the following limiting Fisher information per block at zero.

| Allowed processing | Information per block |
| --- | --- |
| Fixed separate Bell allocations | 1/8 |
| Collective one-way processing | 2/5 |
| Collective processing with return messages | 1 |

[Quantum Telescope Entanglement Cost](https://github.com/GoGoKo699/Quantum-Telescope-Entanglement-Cost) supplies the [one-way formula and two-block example](https://github.com/GoGoKo699/Quantum-Telescope-Entanglement-Cost/blob/4c9733f5e843f5b4cd478d0d5fa34e6040acd6e3/science/fisher.md). Here the [compression protocol](science/one-way.md) and [entropy bound](science/entropy-bound.md) determine the sharp rate. The comparison uses the same promised inputs in all three rows. The thermal theorem below includes vacuum and multiple photons.

## The thermal resource law

Let $`\varepsilon`$ be the known mean number of photons per pair of temporal modes and $`n=N\varepsilon`$ the expected total in $`N`$ independent pairs. For any fixed $`C\gt1`$ require mean squared error at most $`C/n`$ uniformly over real visibilities from −1 to 1.

In the joint limit $`n\to\infty`$ and $`\varepsilon\le n^{-1/2-\delta}`$ for fixed $`\delta\gt0`$, the minimum initial Bell-pair supply is

```math
E_C=\Theta_{C,\delta}\big(
\sqrt n\log_2(1/\varepsilon)\big).
```

| What is established | Where to check it |
| --- | --- |
| One estimate per exposure, with vacuum and every photon number included | [Source and assumptions](science/model.md) |
| Local compression and coherent comparisons achieve the upper bound | [Receiver](science/receiver.md) and [circuit costs](science/resources.md) |
| The worst-case error approaches the direct-interference benchmark as the settings are tuned | [Precision calculation](science/precision.md) |
| Even arbitrary collective local processing and interactive classical communication require this order | [Lower bound](science/converse.md) |

## A concrete budget

At brightness 1/256, take 262,144 slots for 1,024 expected photons. The basic schedule stores 1,024 blocks of 256 slots each. Each local record uses nine qubits. Teleporting all of Alice's compressed records would cost 9,216 Bell pairs.

The collective circuit uses 31 round trips of 21 qubits each way, or **1,302 Bell pairs**. It extracts one statistic. The procedures deliver different information and can have different errors. The [finite risk table](verification/README.md) gives the numerical performance of this schedule. [Tighter precision](science/precision.md) can increase the cost considerably.

The main physical demand is keeping the records coherent through all those exchanges. Capture, phase calibration and local control are idealized. The theorem concerns initial entanglement. The best Bell-pair prefactor and the matching cost at fixed brightness remain open.

## Reading and reproduction

- [Science guide](science/README.md) connects the optical measurement to both bounds.
- [Learning bridge](learning/README.md) and [30 milestones](learning/MILESTONES.md) build the argument from quantum channels and state discrimination.
- [Related work](references/RELATED_WORK.md) compares the result with time tagging, state transfer and optical reference protocols. The [LLM guide](llms.txt) maps questions to sources.

Run from the repository root with Python 3.10 or later.

```sh
python -m pip install -r verification/requirements.txt
python -m unittest discover -s verification -v
python verification/test_receiver.py
python verification/capped_receiver.py
OPENBLAS_NUM_THREADS=1 python verification/stress_entropy.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
