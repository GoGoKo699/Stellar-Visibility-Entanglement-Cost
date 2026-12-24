# From a teleportation circuit to a telescope

[Project home](../README.md) · [Thirty milestones](MILESTONES.md) · [Science guide](../science/README.md)

Use John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/) (Cambridge University Press, 2018). The author's standard-layout chapters below give a common language for two experiments. In a [thermal exposure](../science/model.md), the telescopes estimate a visibility across all photon numbers. With [one photon promised in each block](../science/one-way.md), we ask how much information survives when only Alice sends messages. The book works in finite dimensions. The thermal source and the passage from finite cutoffs to all occupations are additional steps here.

## What a record can retain

Read [Chapter 2, §§2.1–2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) on states, channels and measurements. A single local record has a vacuum label, one label for each slot, and one overflow label. With just two slots the coherent part has dimension three. Keeping only the local photon number would merge two different arrival times and would also reveal which station got the photon.

To see what must survive, consider the sum and difference of the states “photon at Alice in slot one” and “photon at Bob in slot one.” They have the same local probabilities. The off-diagonal term contains the sign. A measurement of the local vacuum erases exactly that term. The [compression channel](../science/receiver.md) preserves the whole low-occupation subspace. Its adjoint sends the three score effects on records back to the physical effects, so every score probability can be computed on the smaller system.

## What can cross the baseline

Read [Chapter 6, §§6.1 and 6.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf) on separable operations, local operations with classical communication and teleportation. A corrected teleportation is the identity channel on its input even when that input is entangled with other registers. In this project the other registers include a clock. A classical announcement of which record to fetch would erase the superposition of addresses.

Follow one [round trip](../science/resources.md). Alice moves a selected record into scratch space, teleports it and the controls, and receives them back after Bob's exchange. Undoing the selection returns the record to its original address. The operation leaves an exchange eigenstate unchanged except for a sign. On a block with zero or several photons, the two control choices supply opposite signs. Their average is zero.

For example, four blocks with scores plus, zero, minus, plus give five positive signs in eight address states. The positive fraction is 5/8 and the mean sign is 1/4. The walk turns that mean into a cosine. The [clock and calibration](../science/receiver.md) convert a Fourier outcome to an estimate. [Precision](../science/precision.md) explains why sampling the blocks and reading the clock make separate contributions to error.

## What the receiver must distinguish

Read [Chapter 3, §3.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) on binary discrimination. A uniformly accurate estimator must reliably tell apart small opposite visibilities. The trace norm bounds a difference of measurement probabilities. A direct bound alone does not count the entanglement.

Return to [Chapter 6, §6.2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf) on partial transposition. Here it is the measurement effect and its complement that stay positive after transposition. The shared pairs sit on the input side and contribute a factor of two per pair. The optical coherence moves from between two one-photon states to between vacuum and a two-photon matrix index. Because vacuum already carries most of the weight, the norm grows only quadratically in the small coupling.

The [converse](../science/converse.md) first restricts the effects to finite local cutoffs, then uses the summable thermal tail to pass to the limit. The final step uses an additional mathematical idea. Continue the probability to complex arguments, approximate it by a polynomial, and bound its slope on the central part of the physical interval. A small Bell budget makes the slope too small for the test. Complex arguments are a proof device. Every experimental parameter is real.

## What changes when only Alice sends messages

Suppose each of $`L`$ independent blocks contains exactly one photon. Its bin is uniform among $`M`$ possibilities and hidden from both telescopes. The two paths have relative sign $`s_i=\pm1`$ with mean $`v`$. In a thermal block, even after conditioning on one photon the mean sign is [generally different](../science/receiver.md#what-a-block-contributes). For example, with four slots of brightness 1/4 and visibility 0.6, the [conditional thermal mean](../science/README.md#a-calibration-example) is 5/9. The promised source gives 0.6.

For an outcome of probability $`p(v)`$, the statistical score at zero is $`p'(0)/p(0)`$ on the support. Fisher information is its mean square. Seeing the signs would give score $`\sum_i s_i`$ and information $`L`$. Bob sees a record whose score is the conditional mean of that sum given his record. This bounds his information by $`L`$. The [one-way calculation](../science/one-way.md#the-promise-and-rate) keeps every loss and overflow flag in the distribution.

Now give Alice room to teleport just one bin label from two blocks. She keeps her two occupancy bits coherent. If only the first bit is set, Bob has a photon in the second block. If only the second is set, he has a photon in the first. On successful branches without loss these complementary patterns let Bob undo the phase from Alice's Hadamard measurement of her bits. He can locate a transmitted label even when its value coincides with the padding symbol. The [finite example](../verification/README.md#one-photon-blocks) shows how a cap can spoil interference when just one path would overflow.

## How one memory limits many comparisons

Read [Chapter 5, Eq. (5.185)](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf) on strong subadditivity. Conditioning on an additional system can only decrease conditional entropy. For an outcome string $`X`$ and a quantum reference $`R`$, the chain rule therefore gives

```math
H(X\mid R)\le \sum_i H(X_i\mid R).
```

In the [entropy proof](../science/entropy-bound.md), fix Alice's message and a pattern of $`t`$ occupied sites. The reference purifies the label matrix and has entropy at most the initial Bell supply $`E`$ in bits. A single choice of measurement bases makes the joint label entropy at least $`t(\log_2 M-1)`$. Conditional on all outcomes, the reference is pure. The inequality above then bounds the sum of the $`t`$ deficits $`\log_2 M-H(X_i\mid R)`$ by $`t+E`$. The memory enters that sum only once. These measurements serve the proof. The receiver preserves interference between neighboring patterns.

To turn that entropy statement into a limit on Fisher information, the proof [splits a matrix smoothly](../science/entropy-bound.md#a-smooth-split) using a Sylvester equation. The split controls contributions from overlapping label spaces even when their matrices fail to commute. The [numerical checks](../verification/README.md#matrix-and-entropy-checks) include a case in which dropping entries at a sharp threshold breaks the required bound.

With $`M=L`$ and $`E=\lfloor L\log_2 L/8\rfloor`$, the limiting information per block is $`1/8`$ for [fixed separate allocations](../science/one-way.md#fixed-separate-allocations) and $`2/5`$ for collective one-way processing. Allowing return messages lets the [clock](../science/receiver.md#a-finite-sine-clock) reach one in the limit. The [comparison](../science/one-way.md#an-interactive-benchmark-on-the-same-input) holds the promised input and the budget fixed. The thermal theorem measures worst-case squared error over the full visibility interval.
