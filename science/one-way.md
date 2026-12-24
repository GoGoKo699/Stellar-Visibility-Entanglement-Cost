# One-way visibility from hidden photon bins

How much does the [clock's return trip](resources.md) buy? A sharp comparison is possible when every block contains one photon. Keep the common real visibility and the coherent memories. Vary only the allowed messages.

## The promise and rate

Take $`L`$ independent blocks. Each has a secret uniformly random bin $`j`$ in $`1,\ldots,M`$ and an independent sign $`s`$ of mean $`v`$. The state is

```math
 (|j,0\rangle+s|0,j\rangle)/\sqrt2.
```

Use ideal phase control, arbitrary collective local storage and $`E`$ initial Bell pairs. There is no other quantum link. Alice sends classical messages and Bob records every outcome. Let $`F_{\rightarrow}`$ be the supremum of the classical Fisher information of that record at $`v=0`$. If $`M,L\to\infty`$ and $`E/(L\log_2 M)\to r`$, then

```math
 \lim\frac{F_{\rightarrow}}L
 =\min\left\{1,\frac{4r}{1+2r}\right\}.
```

The [entropy bound](entropy-bound.md) proves the upper bound. The full hidden score is $`\sum_i s_i`$, of variance $`L`$. Every record score is its conditional expectation, giving the independent upper bound $`L`$. Below we attain the rate by transmitting a capped sequence of labels. No relation between the two growing sizes is required.

At $`M=L`$ and $`E=\lfloor L\log_2 L/8\rfloor`$, fixed separate allocations approach **1/8** per block. Collective one-way processing reaches **2/5**. With return messages the same input yields **one** per block asymptotically using a vanishing fraction of this budget.

This experiment takes the one-photon input as given. In the [thermal receiver](receiver.md) the one-photon event itself has a parameter-dependent probability and conditional sign mean $`v/[1+t(1-v^2)]`$ at half-brightness $`t`$. The one-way bound here concerns local information for the promised input. It does not price uniform risk for thermal light.

## The edge formula

The [hidden-bin sign model](https://github.com/GoGoKo699/Quantum-Telescope-Entanglement-Cost/blob/4f9085e587c6588ed3c165316842e23ea78d6fce/science/model.md) supplies the ensemble at zero. Its [one-way reduction](https://github.com/GoGoKo699/Quantum-Telescope-Entanglement-Cost/blob/4f9085e587c6588ed3c165316842e23ea78d6fce/science/bias.md) applies across all blocks. Bob can postpone all operations. Refine Alice's outcomes to rank-one bras. Contracting the bra for message $`z`$ with the shared pair gives a map $`A_z`$ from her signals to Bob's $`D=2^E`$ dimensional register, with entries $`\langle a_z|u,k\rangle/\sqrt D`$ in row $`k`$, column $`u`$. Her reduced input is independent of $`v`$.

For the pattern $`T`$ of $`t`$ Alice-occupied sites put $`W_T=M^{-t/2}A_{z,T}`$ using the corresponding columns. Write $`G_T=W_T^\dagger W_T`$, $`w_T=\mathrm{Tr}(G_T)`$, suppressing $`z`$. These Gram matrices have rank at most $`D`$. Completeness gives $`\sum_z w_T=1`$ for every pattern. Integrals replace sums for continuous outcomes.

At zero each pattern gives $`2^{-L}W_TW_T^\dagger`$ tensored with the uniform density on the remaining bins. Different patterns are orthogonal at Bob. A derivative flips one site $`i\in T`$. Call $`S=T\setminus\{i\}`$ the parent. After stripping the spectators and common factor, the derivative from $`S`$ to $`T`$ has block columns $`W_{T,j}W_S^\dagger/\sqrt M`$, where $`j`$ fixes the added bin. This follows by differentiating the one-block off-diagonal weight $`v/(2M)`$.

Use eigenpairs $`(\beta_b,|b\rangle)`$ on the support of $`G_T`$ and $`(\alpha_a,|a\rangle)`$ for a full basis of $`G_S`$. In the corresponding left singular bases the squared derivative entry is $`\beta_b(\alpha_a/M)|\langle j,a|b\rangle|^2`$. Divide by the sum of the endpoint weights and multiply by four for each unordered pair, as prescribed by the symmetric logarithmic derivative (SLD). The resulting information with optimal Bob readout is

```math
\begin{aligned}
 \gamma_{ba}&=\frac{\alpha_a}{M\beta_b},\\
 g_{z,T,i}&=\sum_{b,a,j}
 \beta_b|\langle j,a|b\rangle|^2
 \frac{\gamma_{ba}}{1+\gamma_{ba}},\\
 F&=4\cdot 2^{-L}\sum_{z,T}\sum_{i\in T} g_{z,T,i}.
\end{aligned}
```

The SLD $`J`$ solves $`2\dot\rho=J\rho+\rho J`$. Its spectral measurement attains the Fisher bound by Cauchy–Schwarz on each effect. The SLD measurement acts on the entire conditional state. The [collective converse](entropy-bound.md) bounds the sum of these terms without assigning a separate quantum register to each site.

## Compression with a fixed Bell budget

Fix a transmission probability $`0\lt q\lt \min(2r,1)`$. Alice applies the diagonal filter $`|0\rangle\langle0|+\sqrt q\,P_{\mathrm{occ}}`$ with complementary operators $`\sqrt{1-q}|0\rangle\langle j|`$ and reports the loss flags. A loss has zero derivative. On the retained branch each label has unnormalized path matrix

```math
 \frac{1}{2M}\begin{pmatrix}q&v\sqrt q\\v\sqrt q&1\end{pmatrix}.
```

This gives $`2q/(1+q)`$ per block before compression, including all outcomes.

Write $`\ell=\log_2 M`$. Put $`k=\min(L,\lfloor E/\ell\rfloor)`$. Alice projects coherently onto at most $`k`$ retained local photons, reporting overflow separately. On success she packs their ordered labels into $`k`$ slots of size $`M`$, padding with a fixed symbol, and keeps the binary occupancy mask. A reversible encoding is possible because the mask specifies the length and positions. She measures the mask in the Hadamard basis and sends the result. On unflagged sites Bob's occupancy is the complementary mask. On lost sites Alice's retained mask is zero. Bob can therefore undo every measurement phase coherently, without reading his positions. Alice teleports the label register in $`\lceil k\ell\rceil\le E`$ qubits. Bob can reconstruct both paths locally.

## Exact information of this receiver

At zero, successful projection simply deletes edges with an endpoint above the cap. For the derivative in site $`i`$, both endpoints survive precisely when at most $`k-1`$ other sites have a retained Alice photon. Those independent spectator events have probability $`q/2`$. Overflow probabilities are independent of $`v`$ and Bob records the flag. An SLD readout on success therefore yields

```math
 \frac{F_{\mathrm{cap}}}L=\frac{2q}{1+q}\,
 \Pr\{\mathrm{Bin}(L-1,q/2)\le k-1\}.
```

Since $`k/L\to\min(1,r)\gt q/2`$, the probability tends to one by the law of large numbers. Take $`q`$ up to $`\min(2r,1)`$ after the limit. The zero-rate case follows from nonnegativity and the upper bound. This proves the rate above.

## Fixed separate allocations

For one block let $`a_z`$ be the unscaled vacuum weight and $`\lambda_{zk}`$ the squared singular values of the occupied map, padded to rank $`d\le M`$. The edge formula gives $`2/M`$ times the sum of $`a_z\lambda_{zk}/(a_z+\lambda_{zk})`$. This harmonic term is homogeneous and concave, and its arguments sum to $`d`$ and $`M`$ over messages and indices. Thus the information is at most $`2d/(M+d)`$. Full timing at rank $`M`$ attains one by reading the sign.

If block $`i`$ receives $`e_i`$ Bell pairs, its information is at most $`\min(1,2\cdot2^{e_i}/(M+2^{e_i}))`$. Fix $`0\lt \delta\lt 1`$. At most $`E/[(1-\delta)\log_2 M]`$ blocks can receive at least $`(1-\delta)\log_2 M`$ pairs. All others contribute at most $`2M^{-\delta}`$ each. Letting $`\delta`$ tend to zero bounds the fixed separate rate by $`\min(r,1)`$. Filling as many blocks as possible with $`\lceil\log_2 M\rceil`$ pairs attains this limit. The count applies to a fixed allocation of integer Bell pairs and separate processing, including random mixtures of such allocations.

## An interactive benchmark on the same input

The [stellar visibility receiver](receiver.md) uses a coherent address to select a signed swap. With the one-photon promise, each selected exchange has eigenvalue $`s_i`$. The address is prepared uniformly and reflected about that state after the controlled exchange. Conditional on the sign string the walk on the span of the uniform vector and its signed image has eigenphase cosine $`x=L^{-1}\sum_i s_i`$. This conditioning is only a calculation of the distribution.

Put $`Q=K+1`$ and $`a_j=\sqrt{2/Q}\sin((j+1)\pi/Q)`$ for $`0\le j\lt K`$, with $`a_K=0`$. On branch $`j`$ apply $`j`$ steps. For an eigenphase $`\theta`$, the inverse Fourier readout at $`\phi=2\pi h/Q`$ has probability $`|\sum_j a_j e^{ij(\theta-\phi)}|^2/Q`$. The sine recurrence yields $`\sum_{j=0}^{K-2}a_ja_{j+1}=\cos(\pi/Q)`$. Padding removes wraparound, so $`\mathbb E e^{i\phi}=e^{i\theta}\cos(\pi/Q)`$. Taking $`Z=\cos\phi`$ and bounding its squared error by squared chord distance gives

```math
 \mathbb E[Z\mid x]=x\cos(\pi/Q),\qquad
 \mathrm{Var}(Z\mid x)\le \pi^2/Q^2 .
```

At zero $`\mathrm{Var}(x)=1/L`$ and $`\partial_v\mathbb E Z=\cos(\pi/Q)`$. Cauchy–Schwarz against the classical score thus gives

```math
 \frac{F_{\mathrm{return}}}{L}\ge
 \frac{\cos^2(\pi/Q)}{\cos^2(\pi/Q)+\pi^2 L/Q^2}.
```

Choose $`K=\lceil L^{3/4}\rceil`$. Each step teleports the address, controls and Alice's selected record to Bob for the controlled swap and back to Alice to undo selection. The [round trips](resources.md) use $`O(K(\log_2 L+\log_2 M))`$ Bell pairs, which is $`o(L\log_2 L)`$ at $`M=L`$. Alice can send the final readout to Bob. This proves the comparison using a protocol that needs messages in both directions. The thermal model includes other photon sectors.

[Science guide](README.md) · [Numerical tests](../verification/README.md) · [Thermal precision](precision.md)
