# Why one fringe can cost less than transferring the light

A local detector can reveal when a photon arrived, but it also reveals which telescope received it. The two paths must still interfere to determine the sign of the visibility. A standard solution keeps the path coherent while collecting arrival labels. Here the same visibility persists throughout the exposure. That lets the telescopes ask a single question about the aggregate interference.

## From a photon to a statistic

1. [The experiment](model.md) specifies the exact thermal state. The balanced outputs are independent geometric counts. This basis also defines the ideal measurement if the beams can meet.
2. [The receiver](receiver.md) groups slots so that roughly one photon is expected in each block. Only the one-photon subspace contributes a signed exchange. A second control bit makes every other occupation contribute zero to the mean. The clock estimates the mean using the same stored exposure throughout.
3. [Circuit and costs](resources.md) account for both directions of teleportation. A local scan visits each block on each query. The saving in Bell pairs coexists with large local memory and gate costs.
4. [Precision](precision.md) separates sampling fluctuations from clock error. The receiver approaches the best possible leading risk by shortening the blocks and increasing the clock size.
5. [The converse](converse.md) uses all allowed visibilities at once. After transposing one site, a small coherence couples the vacuum to a two-photon matrix index. This suppresses the growth of the analytically continued decision probability. A low-degree polynomial then approximates it unless the initial entanglement is large. Such a polynomial cannot resolve the required change near zero.

## Is a return path necessary?

The [one-photon comparison](one-way.md) fixes the input and varies the communication rule. For a common sign mean the one-way receiver packs only the retained bin labels. Its [converse](entropy-bound.md) charges the memory once across all possible changes of one path. Applied to the same promised input, the interactive clock can recover asymptotically all the local Fisher information with fewer Bell pairs. The [two-block receiver](https://github.com/GoGoKo699/Quantum-Telescope-Entanglement-Cost/blob/b822cbd4a02167e380f5fcaa8a11d71d30d49ecd/science/fisher.md) shows why simply adding separate limits fails.

## A calibration example

Take four slots of brightness 1/4 and true visibility 0.6. The normal-mode means per slot are 0.2 and 0.05. The probabilities of one plus photon and one minus photon, respectively, **with every other mode empty**, are approximately 0.26450 and 0.07557. Their difference is approximately 0.18893. Even after conditioning on a single photon the mean sign is only 5/9. This is why the receiver inverts the exact block response.

## What the comparison says

As a baseline, send each compressed local record to the other site, using one Bell pair per teleported qubit. The receiving site measures the signed exchange on every block. The variance of the empirical mean is at most the reciprocal of the block count, and the same calibrated inverse has bounded slope. This gives the shot-noise order but spends a logarithmic number of pairs for each block. The collective receiver applies the exchange coherently only on a selected register and uses a square-root number of selections.

A [single-photon sign test](https://github.com/GoGoKo699/Quantum-Telescope-Entanglement-Cost) already shows why a single unknown arrival time can be costly. Multiplying that lower bound by the number of blocks would impose a separate answer for each block. The collective converse instead tests two nearby common visibilities. Its conclusion concerns the whole exposure.

[Prior work](../references/RELATED_WORK.md) · [Numerical checks](../verification/README.md) · [Learning route](../learning/README.md) · [Project home](../README.md)
