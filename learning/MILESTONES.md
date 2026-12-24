# Thirty milestones from a thermal mode to a network cost

The [reading guide](README.md) introduces John Watrous, *The Theory of Quantum Information* (2018). References marked W point to background in that book. The linked science sections apply these ideas to light.

The first twelve milestones establish the experiment, the allowed operations and the precision benchmark. The next eighteen build the receiver and prove its cost is necessary. Earlier milestone numbers identify the ideas each step uses.

## Phase I · Background and preliminaries

Start with a single mode, then connect two sites, their operations and an exposure of many independent slots. The phase ends with the precision available if the beams can meet.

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

Use M03 and M04 to distinguish [allowed communication](../science/model.md#rules-and-risk) from the resources consumed by [teleportation](../science/resources.md#bell-pairs-and-communication). This fixes the cost per transmitted qubit. W §§6.1 and 6.3.1.

#### M09. What grows in a longer exposure?

From M01 and M02, separate the slot count, brightness and expected photon count. The [sparse limit](../science/model.md#resource-theorem) links their rates while the realized count remains random.

#### M10. What does a uniform guarantee require?

Use M05 and M09 to interpret [worst-case squared loss](../science/model.md#rules-and-risk). The constant-zero estimate explains why restricting the parameter to a shrinking interval would change the problem.

#### M11. How well does direct interference work?

From M02 and M09, calculate the variance of the [normalized count difference](../science/precision.md#when-the-light-can-travel). This supplies a precision target for separated receivers.

#### M12. Could a biased joint measurement beat that target?

Combine M05, M10 and M11. The common number basis reduces any measurement to a randomized count rule. The [prior information bound](../science/precision.md#when-the-light-can-travel) establishes the optimal leading risk factor of one.

## Phase II · Narrative and innovation

The receiver turns local records into one estimate across the exposure. The lower bound follows a parallel route from one optical pair to an arbitrary collective measurement. Both arguments meet at the total Bell supply.

### A statistic that survives local storage

#### M13. What should a block score?

From M02 and M09, derive the two exact [one-photon probabilities](../science/receiver.md#what-a-block-contributes). Their difference calibrates the exchange score, while empty and multiphoton blocks contribute zero.

#### M14. Which information can each site discard?

Use M04, M05 and M13 to pull the three [score projections](../science/receiver.md#local-compression-without-a-herald) back through the local channels. This explains why measuring local occupancy would destroy information the compression retains. W §§2.2 and 2.3.

#### M15. How can a phase query represent zero?

Using M14, average the [two commuting signs](../science/receiver.md#how-the-phase-encodes-an-average) on each sector. Opposite phases cancel on zero scores, and tracing out records justifies conditioning on a whole score string.

#### M16. Where does the exposure average appear?

From M15, follow the uniform address and its signed image through the [reflection step](../science/receiver.md#how-the-phase-encodes-an-average). The invariant plane gives the mean as a phase cosine, including the limiting one-dimensional cases.

#### M17. How accurately can the clock read that cosine?

Use M16 and the [padded sine sequence](../science/receiver.md#a-finite-sine-clock) to compute the first circular moment. Removing the wraparound term bounds the mean squared error by a constant divided by the squared clock length.

#### M18. How does an approximate score become a visibility?

Combine M10, M13 and M17 in the [clipped inverse](../science/receiver.md#from-cosine-to-visibility). A uniform lower bound on slope converts sampling and clock errors into the required risk, including at both endpoints.

### Physical cost and precision

#### M19. What crosses the baseline during a query?

From M08 and M15, trace the scratch registers through [selection, teleportation and reversal](../science/resources.md#one-controlled-step). Returning the control coherently lets the clock reuse the exposure. W §6.3.1.

#### M20. What does a complete measurement cost?

Use M17 and M19 to count [round trips and pairs](../science/resources.md#bell-pairs-and-communication). Separate [capture](../science/resources.md#registers-and-capture), [scans and storage](../science/resources.md#local-gates-and-space) and [synthesis error](../science/resources.md#precision-and-classical-work) to expose the local costs of this saving.

#### M21. What fixes the leading clock error?

Starting from M17, retain the wraparound term in the [second Fourier moment](../science/precision.md#the-second-fourier-moment). The resulting fourth-moment bound controls the loss from [clipping at zero visibility](../science/precision.md#sampling-and-clipping).

#### M22. How close can the separated receiver get to the central benchmark?

Combine M12, M18, M20 and M21. [Choose block size first and clock length second](../science/precision.md#choosing-a-precision) to reach any fixed risk factor above one while preserving the Bell-pair order.

### A limit on every collective receiver

#### M23. What decision must an accurate estimate support?

Apply M06 and M10 to two nearby visibilities of opposite sign. The [threshold test](../science/converse.md#from-risk-to-a-test) forces a fixed probability gap over a shrinking interval. W §3.1.1.

#### M24. How can a physical decision be studied at complex arguments?

From M01, M07 and M23, insert the same complex argument in both [thermal weights](../science/converse.md#complex-thermal-input). A rank bound in each photon sector ensures convergence even after transposition.

#### M25. Why does the norm grow only at second order?

Use M24 to [group vacuum and single excitations](../science/converse.md#why-growth-starts-at-second-order). Transposition moves coherence beside the vacuum. The resulting singular values and a bound on all higher sectors control one slot.

#### M26. Why does the argument cover adaptive protocols?

Combine M05, M07 and M08 on [finite product cutoffs](../science/converse.md#charging-the-bell-registers). Conjugating Bob’s operations preserves both decisions, which makes the transposed effect a positive contraction. W §§6.1 and 6.2.3.

#### M27. How does the initial Bell supply enter the probability bound?

Using M24, M25 and M26, [pass to the limit in the trace pairing](../science/converse.md#charging-the-bell-registers). The optical norms multiply across slots, and each extra Bell pair doubles the allowed growth.

#### M28. Where is sparse brightness essential?

From M09 and M27, [choose a growing disk](../science/converse.md#how-much-polynomial-degree-is-necessary) and bound the Taylor tail on the physical interval. A small Bell budget would give an accurate low-degree approximation.

#### M29. Why must such a polynomial fail?

Use M23 and M28 with the [interior derivative bound](../science/converse.md#the-polynomial-inequality-used-above). The required probability gap forces a degree on the scale of the square root of the expected count.

#### M30. Which cost is now determined?

Compare M20 and M22 with the [lower bound from M29](../science/converse.md#how-much-polynomial-degree-is-necessary). For any fixed risk factor above one, the [sparse-limit cost](../science/model.md#resource-theorem) scales as the square root of the expected photon count times the logarithm of inverse brightness. The leading Bell coefficient and the fixed-brightness law remain open.
