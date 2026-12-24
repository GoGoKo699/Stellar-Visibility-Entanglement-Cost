# Circuit and resource accounting

[Science guide](README.md) · [Model](model.md) · [Receiver proof](receiver.md) · [Converse](converse.md)

The [receiver](receiver.md) uses a coherent memory at each site for the full exposure. The resource in the theorem is the total supply of independent Bell pairs at the start. This page counts the other work needed to use that supply. All logarithms in the circuit counts are base two.

## Registers and capture

Use the following widths for a record, a block address and the clock, respectively.

```math
\begin{aligned}
b_r&=\lceil\log_2(m+2)\rceil,\\
b_i&=\lceil\log_2 L\rceil,\\
b_j&=\lceil\log_2 Q\rceil.
\end{aligned}
```

Here $`K=\lceil\sqrt n\rceil`$ and $`Q=K+1`$. Encode block $`i`$ by the integer $`i-1`$. Each record uses zero for vacuum, integers one through $`m`$ for single photons and $`m+1`$ for overflow.

An ideal local optical interface is an explicit assumption. For each retained slot it transfers the vacuum and one-photon states coherently into a three-symbol register with a common environment state. It maps each number state of occupation at least two to the third symbol with a separate orthogonal environment state. This is an isometry followed by a discard. The discarded environment can carry unbounded occupation. We count one such interface use per site per retained slot, with no claim of a qubit gate decomposition of the optical interface.

Process the slots of a block in order. Update a running record reversibly with fresh garbage space and then discard the garbage.

- A vacuum leaves the record unchanged. A single photon at slot $`j`$ with an empty record sets the record to $`j`$. Both cases leave identical blank garbage on the low sector. The old record cannot already contain $`j`$.
- A second photon, an incoming overflow or an already saturated record sets the output to overflow. Keep the input record and incoming symbol in the garbage on this branch, with a distinguishing flag.

For example, compute the new record and overflow flag into clean space. When the output is below overflow, erase the old symbol and record by XOR with their unique reconstruction from the new label and the known slot. This coherent erasure preserves matrix elements between vacuum and one photon. On overflow the environment retains distinguishable histories. This realizes the block channel exactly using comparisons and controlled bit operations, with $`O(b_r)`$ elementary gates per slot, $`O(b_r)`$ temporary qubits and $`Lm\le N`$ interface uses per site. No arrival labels are given to the receiver.

## One controlled step

Alice holds the clock, the block address, the bit $`c`$ and a step enable bit $`f`$. The enable bit can itself be in superposition. Use the same communication schedule for both values of $`f`$.

1. Alice scans all records. Starting with one blank scratch register, she compares the address with each position, conditionally exchanges that record with scratch and uncomputes the comparison. Only the addressed record moves on each branch.
2. Alice teleports the scratch register, block address, $`c`$ and $`f`$ to Bob. Bob applies the Pauli corrections before using them. He selects his own record into local scratch by the same scan.
3. Bob computes a bit $`s`$ for one vacuum and one valid single-photon label, in either order. If $`f=s=1`$ he swaps the two scratch registers. He applies a minus sign if $`f=c=1`$ and $`s=0`$. The predicate is invariant under exchange, so Bob can clear it by recomputation. He undoes his scan.
4. Bob teleports Alice's scratch and the three controls back. Alice applies the corrections and undoes her scan, writing any exchanged contents back to the addressed location.
5. Enabled by $`f`$, Alice applies the address reflection about $`|u\rangle`$, including the bit $`c`$. This completes the ordered step $`W`$.

Unused addresses trigger no scan exchange and can be given identity action in the selected query by checking address validity. Unused labels can be treated as overflow. An arbitrary unitary extension on unused clock codes suffices. All work bits are cleared before the next step. Teleportation with corrections transmits the register even when entangled with untouched systems. Its classical transcript is independent of the data. Thus no step reveals the address, the sign or the clock value.

## Preparing the register and reading the clock

Prepare the uniform address with a binary prefix tree. For each prefix, rotate the next bit with squared amplitudes proportional to the numbers of valid leaves in its two subtrees. Skip empty prefixes. Use a Hadamard for $`c`$. Write $`A`$ for this preparation. Implement the reflection by conjugating $`2|0\rangle\langle0|-I`$ by $`A`$, controlling the central phase by $`f`$. The sign of the reflection matters under control. This construction uses known local rotations and no preparation or inverse of the light.

Prepare the sine amplitudes once by the same tree with leaf weights $`a_j^2`$ and one zero. For each integer $`d=1,\ldots,K-1`$, compute $`f=[j\ge d]`$ from the clock, run the controlled step and undo the comparison. Each populated clock branch receives exactly $`j`$ steps. There are $`K-1`$ round trips. Apply the inverse Fourier matrix on the first $`Q`$ codes, measure and evaluate the clipped inverse in the receiver proof. Assign any unused readout code the estimate zero.

### Local gates and space

Count arbitrary one-qubit gates and elementary reversible and two-qubit gates. Constant-size controlled gates take constant cost. An equality test or comparison on $`b`$ bits uses $`O(b)`$ gates and clean work bits, including reversal. A scan costs $`O(L(b_i+b_r+1))`$ gates. A prefix tree on $`M`$ leaves uses $`O(M(1+\log M))`$ gates with prefix tests. The reflection costs two such preparations plus a controlled phase test. Clock comparisons add $`O(K b_j)`$ gates.

For arbitrary $`Q`$, eliminate the subdiagonal entries of the Fourier matrix by two-level unitary rotations. Reversing the elimination with the diagonal phases uses $`O(Q^2)`$ two-level gates. To couple two basis strings, swap along a path of one-bit changes until the strings are adjacent, apply the controlled rotation, then retrace. Each path costs $`O(b_j^2)`$ gates by testing the other bits at each change.

A sufficient total logical gate bound for both sites, including capture logic and teleportation, is

```math
\begin{aligned}
G=O\big(&Nb_r+Q^2 b_j^2\\
&+K[L(b_i+b_r+1)+b_j]\big).
\end{aligned}
```

Each site holds $`L b_r`$ record qubits and $`O(b_i+b_j+b_r+1)`$ additional active qubits beyond the Bell supply. This assumes arbitrary local wiring and reusable clean ancillas. The scans pay for coherent selection without a random-access memory oracle. Optical storage quality, a shared phase reference and coherent operations across local number sectors are physical assumptions. The records must survive capture and the subsequent communication and computation.

## Bell pairs and communication

Each direction sends $`B=b_r+b_i+2`$ qubits by teleportation. This includes the enable bit, while the clock stays with Alice. Each qubit costs one fresh pair and two classical bits. The initial supply and total correction traffic are

```math
\begin{aligned}
E&=2(K-1)B,\\
C_{\mathrm{bits}}&=4(K-1)B.
\end{aligned}
```

Corrections can be batched into two sequential messages per round trip. The output is local to Alice. Sending a rounded estimate to Bob would add $`O(\log n)`$ classical bits. Each site initially stores another $`E`$ qubits for its halves of the pairs. No recycling credit is taken.

In general the pair cost is

```math
O\big(\sqrt n[\log(1/\varepsilon)+\log n]\big).
```

In the [sparse window](model.md), $`\log n\le \log(1/\varepsilon)/(1/2+\delta)`$, yielding the asserted order. Local work can be much larger than the number of pairs.

## Precision and classical work

The ideal model specifies the brightness, which determines the integer schedule. With a numerical brightness input one can also use nearby integer sizes of the same orders, calibrating with the actual block length. A change of one in a floor or ceiling has no asymptotic effect.

For a conservative synthesis budget, let $`G_0`$ upper bound the actual number of logical gates and interface calls. Give each implemented channel error at most $`1/(nG_0)`$ in half diamond norm, including any rounded rotations. A telescoping sum bounds final total variation by $`1/n`$, hence adds at most $`4/n`$ to risk for an output clipped to the physical interval. For unitary gates the operator norm error suffices. Angle precision of order $`1/(nG_0)`$ costs $`O(\log(nG_0))`$ bits per elementary angle. This is a logical rotation budget. A fixed gate library must additionally pay its compilation cost for each rotation at that tolerance. Memory and Bell states are ideal here. Any accumulated storage or supply error must also fit an inverse-linear total error budget for this argument to apply.

Tree weights and Fourier rotations depend only on known integers. They may be tabulated offline using interval arithmetic, refining until the synthesized transformations meet the budget. For exact zero tests the Fourier entries are roots of unity and the sine weights are algebraic, so algebraic elimination is also possible. This preprocessing and the classical gate list are separate from coherent space. A list of logical gates including their locations and rounded angles takes $`O(G_0\log(nG_0))`$ classical bits.

### One finite gate library

For an explicit, loose bound, include exact Toffoli gates, single-qubit Clifford gates, CNOT and rotations about the $`y,z`$ axes by $`4\pi\alpha`$, where $`\alpha=(\sqrt5-1)/2`$. Include the corresponding controlled rotations and the phase gate with phase $`2\pi\alpha`$. Euler angles and a phase on the enable bit then suffice for any controlled one-qubit unitary, including its relative phase.

For consecutive Fibonacci numbers $`p,q`$, one has

```math
|\alpha-p/q|\lt 1/q^2.
```

Indeed, successive ratios straddle the fixed point of $`x\mapsto1/(1+x)`$ and differ by $`1/[q(p+q)]`$ by the recurrence. Since consecutive Fibonacci numbers are coprime, the multiples of $`p/q`$ from zero through multiplier $`q-1`$ form a uniform grid modulo one. Replacing the ratio by $`\alpha`$ moves each grid point by at most $`1/q`$. Taking the first Fibonacci denominator above a sufficiently large constant times $`nG_0`$ thus approximates each desired rotation within budget by $`O(nG_0)`$ repetitions. The total is $`O(nG_0^2)`$ discrete gates plus optical interfaces. This deliberately slow construction changes neither the messages nor the pair count.

### Classical readout

For the final estimate, bisection on $`[-1,1]`$ works even if $`Z`$ lies beyond the range. Compare $`h`$ at each midpoint with $`Z`$ to absolute difference accuracy $`1/n`$. If the computed difference has magnitude at most $`2/n`$, return the midpoint. Projection and the derivative bound give error at most $`3/(bn)`$ relative to the ideal clipped inverse. Otherwise the comparison is reliable. Stop once the interval has width at most $`1/n`$. This adds an output perturbation of order $`1/n`$ and preserves the risk order.

There are $`O(\log n)`$ comparisons. Evaluate $`D^{m+1}`$ by repeated squaring with $`O(1+\log m)`$ multiplications per comparison. The powers used remain bounded since $`D^{m+1}\le e^{3/2}`$. Relative roundoff in a power can grow by a factor of order $`m+1`$ through squaring, so $`O(\log(n(m+1)))`$ precision bits with guard bits suffice, including the known brightness input to absolute accuracy of order $`1/(nm)`$ or better. Evaluate the cosine once to the same accuracy. No block scores enter this classical computation.
