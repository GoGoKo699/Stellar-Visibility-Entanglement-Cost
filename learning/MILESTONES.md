# Thirty milestones from a thermal mode to a network cost

The [reading guide](README.md) introduces John Watrous, *The Theory of Quantum Information* (2018). References marked W point to background in that book. The linked science sections apply these ideas to light.

The first twelve milestones connect the source, allowed operations and two statistical benchmarks. The next twelve develop the thermal receiver and prove its cost is necessary. The last six use the same path coherence to study the effect of a return message under a one-photon promise. Earlier milestone numbers identify the ideas each step uses.

## Phase I · Background and preliminaries

Start with a single mode, then connect two sites, their operations and an exposure of many independent slots. The phase ends with the precision available if the beams can meet and the information available if every sign were known.

### The source and its description

#### M01. What fluctuates in a thermal mode?

No prerequisites within this map. Recover the mean and vacuum weight from the [geometric number law](../science/model.md#exact-thermal-source). This fixes the full input distribution. W §2.1.

#### M02. Where is the sign of visibility stored?

From M01, relate the [two normal modes](../science/model.md#exact-thermal-source) to the site modes. Changing the sign exchanges the normal-mode intensities while preserving both local means. W §2.1.

#### M03. Does the source itself supply entanglement?

Use M02 and the [coherent-state mixture](../science/model.md#exact-thermal-source) to explain separability across sites. This identifies what the independent Bell supply adds.

#### M04. What can a local channel preserve?

From M01, follow the environment in the [optical interface](../science/resources.md#registers-and-capture). A common environment state preserves coherence between vacuum and a single excitation. W §2.2.

#### M05. How is a recorded outcome represented?

Use M04 to connect a measurement and subsequent classical processing to a [binary effect and its complement](../science/converse.md#charging-the-bell-registers). Their expectations describe the entire decision. W §2.3.

### Distributed operations and statistical goals

#### M06. What makes two states distinguishable?

From M05, express the difference of two acceptance probabilities as a trace pairing. This gives the operational meaning of the [test gap](../science/converse.md#from-risk-to-a-test). W §3.1.1.

#### M07. What does transposing one site do?

From M03 and M05, compare a product projector with a [transposed Bell projector](../science/converse.md#charging-the-bell-registers). The transposed projector’s trace norm equals the Schmidt rank of the Bell state. W §6.2.3.

#### M08. How can local operations move a quantum register?

Use M03 and M04 to distinguish [allowed communication](../science/model.md#rules-and-risk) from the resources consumed by [teleportation](../science/resources.md#bell-pairs-and-communication). This fixes the cost per transmitted qubit. A return teleportation requires a classical message in the opposite direction. W §§6.1 and 6.3.1.

#### M09. What grows in a longer exposure?

From M01 and M02, separate the slot count, brightness and expected photon count. The [sparse limit](../science/model.md#resource-theorem) links their rates while the realized count remains random.

#### M10. What does a uniform guarantee require?

Use M05 and M09 to interpret [worst-case squared loss](../science/model.md#rules-and-risk). The constant-zero estimate explains why restricting the parameter to a shrinking interval would change the problem.

#### M11. How well does direct interference work?

From M02 and M09, calculate the variance of the [normalized count difference](../science/precision.md#when-the-light-can-travel). This supplies a precision target for separated receivers.

#### M12. What would complete access to the data buy?

Combine M05, M10 and M11. The common number basis reduces any measurement to a randomized count rule. The [prior information bound](../science/precision.md#when-the-light-can-travel) establishes the optimal leading risk factor of one even with bias.

For the [promised source](../science/one-way.md#the-promise-and-rate), each of $`L`$ blocks instead has a single hidden sign with mean $`v`$. Its log probability has derivative equal to that sign at zero. Explain why conditioning the sum of the signs on Bob's record bounds the Fisher information by $`L`$. This local benchmark leaves open how well an estimate works elsewhere on the visibility interval.

## Phase II · Narrative and innovation

The thermal proofs meet at the Bell supply required for one estimate across the exposure. Under a one-photon promise, a second pair of proofs determines how much of the sign information can reach Bob. The clock connects the two experiments.

### A statistic that survives local storage

#### M13. What should a block score?

From M02 and M09, derive the two exact [one-photon probabilities](../science/receiver.md#what-a-block-contributes). Their difference calibrates the exchange score, while empty and multiphoton blocks contribute zero. Explain why even the conditional sign mean can differ from the promised mean in M12.

#### M14. Which information can each site discard?

Use M04, M05 and M13 to pull the three [score projections](../science/receiver.md#local-compression-without-a-herald) back through the local channels. This explains why measuring local occupancy would destroy information the compression retains. W §§2.2 and 2.3.

#### M15. How can a phase query represent zero?

Using M14, average the [two commuting signs](../science/receiver.md#how-the-phase-encodes-an-average) on each sector. Opposite phases cancel on zero scores, and tracing out records justifies conditioning on a whole score string.

#### M16. Where does the exposure average appear?

From M15, follow the uniform address and its signed image through the [reflection step](../science/receiver.md#how-the-phase-encodes-an-average). The invariant plane gives the mean as a phase cosine, including the limiting one-dimensional cases.

#### M17. How accurately can the clock read that cosine?

Use M16 and the [padded sine sequence](../science/receiver.md#a-finite-sine-clock) to compute the first circular moment. Padding removes the wraparound term from that moment. The resulting chord distance bounds the mean squared error by a constant divided by the squared clock length.

#### M18. How does an approximate score become a visibility?

Combine M10, M13 and M17 in the [clipped inverse](../science/receiver.md#from-cosine-to-visibility). A uniform lower bound on slope converts sampling and clock errors into the required risk, including at both endpoints.

### Physical cost and precision

#### M19. What crosses the baseline during a query?

From M08, M15 and M17, trace [selection, teleportation and reversal](../science/resources.md#one-controlled-step). Returning the controls coherently lets the clock reuse the exposure. Count [pairs in both directions](../science/resources.md#bell-pairs-and-communication) and separate this cost from [capture](../science/resources.md#registers-and-capture), [scans and storage](../science/resources.md#local-gates-and-space) and [synthesis accuracy](../science/resources.md#precision-and-classical-work). W §6.3.1.

#### M20. How close can the separated receiver get to the central benchmark?

Use M12 and M17–M19. The wraparound term survives in the [second Fourier moment](../science/precision.md#the-second-fourier-moment). A fourth-moment bound controls [clipping at zero visibility](../science/precision.md#sampling-and-clipping). Explain why [choosing the block size first and clock length second](../science/precision.md#choosing-a-precision) reaches any fixed risk factor above one while preserving the Bell-pair order.

### A limit on every collective thermal receiver

#### M21. How fast must the decision probability change?

Apply M06 and M10 to two nearby visibilities of opposite sign. The [threshold test](../science/converse.md#from-risk-to-a-test) forces a fixed probability gap over a shrinking interval. Use M01 to continue both [thermal weights](../science/converse.md#complex-thermal-input) to the same complex argument. A rank bound in each photon sector ensures convergence even after transposition. W §3.1.1.

#### M22. Why does the transposed norm grow only at second order?

Use M07 and M21 to [group vacuum and single excitations](../science/converse.md#why-growth-starts-at-second-order). Transposition moves coherence beside the vacuum. The singular values of that block and a bound on all higher sectors control the growth for one slot.

#### M23. How does the initial Bell supply constrain even an adaptive measurement?

Combine M05, M07, M08 and M22 on [finite product cutoffs](../science/converse.md#charging-the-bell-registers). Conjugating Bob's operations preserves both decisions, so the transposed effect is a positive contraction. Pass to the limit in the trace pairing. Optical norms multiply across slots and each extra Bell pair doubles the allowed growth. W §§6.1 and 6.2.3.

#### M24. Where does the sparse thermal law come from?

From M09 and M23, [choose a growing disk](../science/converse.md#how-much-polynomial-degree-is-necessary) and control the Taylor tail. The [interior derivative bound](../science/converse.md#the-polynomial-inequality-used-above) forces degree of order at least $`\sqrt n`$ to resolve M21's gap. Match this requirement to M19–M20 to recover the [Bell cost](../science/model.md#resource-theorem) of order $`\sqrt n\log_2(1/\varepsilon)`$. The best coefficient and the fixed-brightness law remain open.

### One photon per block and one direction of communication

#### M25. Which coherences can contribute to Bob's information?

Use M05, M08 and M12 for [one-way communication](../science/one-way.md#the-edge-formula). Bob can defer his operations. Refining Alice's message gives a linear map into his $`2^E`$-dimensional register. At zero visibility a first derivative couples occupancy patterns differing at one site. Explain why one measurement of the symmetric logarithmic derivative per message can collect their contributions even if the separate operators fail to commute. W §§2.2–2.3.

#### M26. How can Alice fit the labels into a fixed supply of pairs?

From M08 and M25, follow the [filter and label compression](../science/one-way.md#compression-with-a-fixed-bell-budget). Alice retains a local photon with probability $`q`$ and reserves room for $`k`$ labels with $`k\log_2 M\le E`$. Bob can undo the phase from her Hadamard measurement using his own complementary pattern and the loss flags. Both interfering paths in a given block survive the cap precisely when at most $`k-1`$ other blocks hold retained Alice photons. Use the [two-block example](../verification/README.md#one-photon-blocks) to distinguish that probability from success of the cap alone.

#### M27. Why does the memory enter the entropy bound only once?

From M25, fix one message and one occupied pattern. Purify its normalized label matrix using a reference of entropy at most $`E`$. In the [entropy proof](../science/entropy-bound.md#choose-one-product-basis), a single product basis gives high joint outcome entropy. Strong subadditivity then bounds the sum of all single-site information deficits. Explain why changing the measurement basis for each deletion would break this argument. W [Chapter 5, Eq. (5.185)](README.md#how-one-memory-limits-many-comparisons).

#### M28. How can entropy control a Fisher contribution when the matrices fail to commute?

Combine M25 and M27 in the [matrix estimate](../science/entropy-bound.md#how-to-bound-a-single-fisher-contribution). Express each deficit in terms of [singular values and basis overlaps](../science/entropy-bound.md#read-the-deficit-in-singular-values). The Sylvester equation [splits the amplitudes smoothly](../science/entropy-bound.md#a-smooth-split). One part has a small weighted column norm and the other has an integrated squared norm controlled by the deficit. Use the [hard cutoff counterexample](../verification/README.md#matrix-and-entropy-checks) to see why both controls matter.

#### M29. Where do the two one-way bounds meet?

Let $`L,M\to\infty`$ with $`E/(L\log_2 M)\to r`$. Sum M28 over messages, patterns and occupied sites using M27. Optimize the [upper bound](../science/entropy-bound.md#the-finite-upper-bound) and apply the ceiling from M12. In M26 the retained fraction at Alice concentrates near $`q/2`$. When both paths fit, the filter supplies $`2q/(1+q)`$ information per block including losses. For positive $`r`$, take $`q`$ up to $`\min(2r,1)`$ after the limit. Explain why the [optimal information per block](../science/one-way.md#the-promise-and-rate) tends to $`\min\{1,4r/(1+2r)\}`$ and why the upper bound alone settles zero rate.

#### M30. What do return messages buy?

Combine M12, M16–M19 and M29. On promised blocks the exchange signs have mean $`v`$. A clock of length $`\lceil L^{3/4}\rceil`$ makes its error negligible compared with fluctuations of the empirical sign mean. Relate the derivative of the clock mean and its variance to Fisher information. For $`M=L`$ the round trips use $`o(L\log_2 L)`$ pairs. At $`E=\lfloor L\log_2 L/8\rfloor`$, [compare the limiting information per block](../science/one-way.md#an-interactive-benchmark-on-the-same-input) of $`1/8`$ for [fixed separate allocations](../science/one-way.md#fixed-separate-allocations), $`2/5`$ for collective one-way processing and one for interactive processing. Identify the different source and uniform risk requirement that make M24 a separate theorem.
