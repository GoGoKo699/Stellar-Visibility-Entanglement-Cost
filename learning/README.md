# From a teleportation circuit to a telescope

[Project home](../README.md) · [Thirty milestones](MILESTONES.md) · [Science guide](../science/README.md)

Use John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/) (Cambridge University Press, 2018). The author's standard-layout chapters below give a common language for the receiver and the converse. The book works in finite dimensions. The [thermal source](../science/model.md) and the passage from finite cutoffs to all occupations are additional steps here.

## What a record can retain

Read [Chapter 2, ``2.1–2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) on states, channels and measurements. A single local record has a vacuum label, one label for each slot, and one overflow label. With just two slots the coherent part has dimension three. Keeping only the local photon number would merge two different arrival times and would also reveal which station got the photon.

To see what must survive, consider the sum and difference of the states “photon at Alice in slot one” and “photon at Bob in slot one.” They have the same local probabilities. The off-diagonal term contains the sign. A measurement of the local vacuum erases exactly that term. The [compression channel](../science/receiver.md) preserves the whole low-occupation subspace. Its adjoint sends the three score effects on records back to the physical effects, so every score probability can be computed on the smaller system.

## What can cross the baseline

Read [Chapter 6, ``6.1 and 6.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf) on separable operations, local operations with classical communication and teleportation. A corrected teleportation is the identity channel on its input even when that input is entangled with other registers. In this project the other registers include a clock. A classical announcement of which record to fetch would erase the superposition of addresses.

Follow one [round trip](../science/resources.md). Alice moves a selected record into scratch space, teleports it and the controls, and receives them back after Bob's exchange. Undoing the selection returns the record to its original address. The operation leaves an exchange eigenstate unchanged except for a sign. On a block with zero or several photons, the two control choices supply opposite signs. Their average is zero.

For example, four blocks with scores plus, zero, minus, plus give five positive signs in eight address states. The positive fraction is 5/8 and the mean sign is 1/4. The walk turns that mean into a cosine. The [clock and calibration](../science/receiver.md) convert a Fourier outcome to an estimate. [Precision](../science/precision.md) explains why sampling the blocks and reading the clock make separate contributions to error.

## What the receiver must distinguish

Read [Chapter 3, `3.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) on binary discrimination. A uniformly accurate estimator must reliably tell apart small opposite visibilities. The trace norm bounds a difference of measurement probabilities. A direct bound alone does not count the entanglement.

Return to [Chapter 6, `6.2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf) on partial transposition. Here it is the measurement effect and its complement that stay positive after transposition. The shared pairs sit on the input side and contribute a factor of two per pair. The optical coherence moves from between two one-photon states to between vacuum and a two-photon matrix index. Because vacuum already carries most of the weight, the norm grows only quadratically in the small coupling.

The [converse](../science/converse.md) first restricts the effects to finite local cutoffs, then uses the summable thermal tail to pass to the limit. The final step uses an additional mathematical idea. Continue the probability to complex arguments, approximate it by a polynomial, and bound its slope on the central part of the physical interval. A small Bell budget makes the slope too small for the test. Complex arguments are a proof device. Every experimental parameter is real.
