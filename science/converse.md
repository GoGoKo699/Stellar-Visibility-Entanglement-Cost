# A lower bound for collective receivers

[Overview](README.md) · [Source model](model.md) · [Matching receiver](receiver.md)

**Theorem.** Take $`N`$ independent pairs from the [thermal model](model.md), with $`n=N\varepsilon`$ and $`0\lt\varepsilon\le n^{-1/2-\delta}`$ for fixed $`\delta\gt0`$. Suppose an LOCC protocol starts with $`E`$ Bell pairs and returns an estimate satisfying

```math
\sup_{-1\le v\le1}
\mathbb E_v[(\hat v-v)^2]\le C/n
```

for a fixed $`C`$. Define

```math
a=4\sqrt{1+C},\qquad
\alpha_\delta=\frac{\delta}{4(1/2+\delta)}.
```

For all sufficiently large $`n`$ depending only on $`C,\delta`$,

```math
E\ge\frac{\alpha_\delta}{16a}
\sqrt n\log_2(1/\varepsilon).
```

The bound allows arbitrary collective processing and local memory. It also holds for a joint measurement on light and Bell registers whenever each binary decision and its complement have positive partial transpose (PPT) on every finite product cutoff described below. The initial Bell budget includes pairs that the protocol might return unused.

The proof tracks one decision probability. Accurate estimation forces it to change by a constant over a distance of order $`1/\sqrt n`$. Partial transposition limits how quickly its analytic continuation can grow. Together these facts force a large initial Bell budget.

## From risk to a test

Accept when $`\hat v\ge0`$, and call the probability $`p(v)`$. Put $`b=a/\sqrt n`$ and take $`n`$ large enough that $`b\le1/2`$. At either $`v=\pm b`$, a wrong decision incurs squared error at least $`b^2`$. Hence

```math
p(b)-p(-b)\ge1-2C/a^2\ge7/8.
```

The measurement is independent of $`v`$. Its acceptance probability stays in $`[0,1]`$ on the entire physical interval. We will use that fact even away from the two test points.

## Complex thermal input

Write $`t=\varepsilon/2`$. Replace $`v`$ by the **same** complex argument $`z`$ in both geometric laws. Write $`P_{rs}`$ for the projector onto $`r`$ plus photons and $`s`$ minus photons expressed in the site basis. The one-slot continuation is

```math
\begin{aligned}
D(z)&=(1+t)^2-t^2 z^2,\\
q_\pm&=\frac{t(1\pm z)}{1+t(1\pm z)},\\
\gamma(z)&=\frac{1}{D(z)}
\sum_{r,s\ge0}q_+^r q_-^s P_{rs}.
\end{aligned}
```

Here $`\Gamma`$ transposes Bob's matrix indices in the local number basis, with no conjugation of the scalar weights. Fix $`R\ge1`$ and assume $`x=t(1+R)\le1/8`$. Throughout $`|z|\le R`$,

```math
\begin{aligned}
|q_\pm|&\le 2x\le1/4,\\
|q_\pm-t(1\pm z)|&\le2x^2,\\
|D(z)|&\ge1+2t-x^2.
\end{aligned}
```

A vector of total photon number $`k=r+s`$ has Schmidt rank at most $`k+1`$, since each local occupation lies between zero and $`k`$. For a unit vector with Schmidt amplitudes $`\lambda_j`$, the transposed projector has eigenvalues $`\lambda_j^2`$ and $`\pm\lambda_i\lambda_j`$ for $`i\lt j`$ on its Schmidt support. Thus

```math
\|P_{rs}^\Gamma\|_1
=(\textstyle\sum_j\lambda_j)^2\le k+1.
```

With $`k+1`$ possible pairs $`(r,s)`$ at fixed $`k`$, both series, original and transposed term by term, converge absolutely in trace norm, uniformly even on a slightly larger disk. They define holomorphic trace-class operators there. This argument gives a meaning to $`\gamma(z)^\Gamma`$ without assuming partial transpose is bounded on the infinite-dimensional trace class.

## Why growth starts at second order

We claim that on this disk of radius $`R`$,

```math
\|\gamma(z)^\Gamma\|_1
\le \exp\big(40\varepsilon^2(1+R^2)\big).
```

Separate the terms with $`k\le1`$ after multiplying by $`D(z)`$. Put $`u=(q_++q_-)/2`$ and $`w=(q_+-q_-)/2`$. Partial transpose moves the coherence between the two single-photon site states into the vacuum and two-photon subspace. In the order $`00,11,10,01`$ the resulting matrix is

```math
\begin{pmatrix}1&w\\w&0\end{pmatrix}
\oplus u I_2.
```

For the first block, the sum of squared singular values is $`1+2|w|^2`$ and their product is $`|w|^2`$. The trace norm of the full displayed matrix is therefore

```math
\begin{aligned}
&\sqrt{1+4|w|^2}+2|u|\\
&\quad\le 1+2t+12x^2,
\end{aligned}
```

using $`|u|\le t+2x^2`$ and $`|w|\le2x`$. The vacuum makes the cost of $`w`$ quadratic. Taking separate norms of the original two one-photon projectors would lose this cancellation.

The remaining terms, still multiplied by $`D(z)`$, have combined trace norm at most

```math
\begin{aligned}
&\sum_{k\ge2}(k+1)^2(2x)^k\\
&\quad\le4x^2\sum_{j\ge0}(j+3)^2 4^{-j}\\
&\quad\le64x^2.
\end{aligned}
```

These terms may overlap the displayed matrix after transposition. The triangle inequality suffices. Restoring the normalization gives

```math
\begin{aligned}
\|\gamma(z)^\Gamma\|_1
&\le\frac{1+2t+76x^2}{1+2t-x^2}\\
&\le1+80x^2.
\end{aligned}
```

Since $`x^2\le\varepsilon^2(1+R^2)/2`$, the claim follows. This accounts for every photon number.

## Charging the Bell registers

Let $`S=2^E`$. Up to local basis choices the Bell resource is the projector $`\Phi_S`$ onto the normalized maximally entangled vector of rank $`S`$. Include Bob's Bell register in $`\Gamma`$. Then $`\Phi_S^\Gamma`$ is swap divided by $`S`$, with trace norm $`S`$.

Absorb local ancillas, randomness and classical processing into the binary effect $`M`$ on the optical and Bell inputs. Define

```math
\begin{aligned}
X(z)&=\gamma(z)^{\otimes N}\otimes\Phi_S,\\
p(z)&=\mathrm{Tr}\big(M X(z)\big).
\end{aligned}
```

This extends the physical test holomorphically. For each integer $`J`$, let $`F_J`$ project every local optical mode onto occupations zero through $`J`$, acting as identity on the Bell registers. Use the compressed effect $`M_J=F_J M F_J`$ on that finite input space.

Restricting the inputs by local isometries preserves LOCC. Conjugate each of Bob's local instruments in fixed bases, keeping the same classical rules. For a map $`\mathcal L`$, this sends $`H`$ to $`\overline{\mathcal L(\overline H)}`$. It conjugates every Kraus operator and preserves complete positivity and normalization. At every finite transcript prefix the branch effect is a product of local effects. Conjugating Bob's Hermitian factor transposes it. Summing or integrating gives the same identity for every event determined by a finite prefix.

For an infinite transcript, the matrix entries of the compressed effects are finite complex measures on events. Equality on finite-prefix events extends to the generated sigma algebra by uniqueness of measures. Thus the two transposed decisions are effects of the conjugated protocol. Limits of protocols preserve both inequalities on each finite input space by closedness. In particular,

```math
0\le M_J^\Gamma\le I.
```

The upper inequality uses the complementary decision. In finite dimensions the trace pairing is invariant under transposing both arguments. The cutoffs are real product projections, so

```math
\begin{aligned}
&|\mathrm{Tr}(M_J F_J X(z) F_J)|\\
&=|\mathrm{Tr}(M_J^\Gamma F_J X(z)^\Gamma F_J)|\\
&\le\|X(z)^\Gamma\|_1.
\end{aligned}
```

The compressed transpose identity holds entrywise by the convergent sector expansion. For each fixed $`N`$, its tensor product is still absolutely trace-norm summable. Since $`F_J`$ increases strongly to identity, $`F_J X(z) F_J`$ tends to $`X(z)`$ in trace norm, as follows by finite-rank approximation. Taking the limit and multiplying the trace norms of tensor factors gives

```math
\begin{aligned}
|p(z)|&\le2^E\|\gamma(z)^\Gamma\|_1^N\\
&\le2^E\exp\big(40 n\varepsilon(1+R^2)\big).
\end{aligned}
```

Only finite compressions of the measurement were transposed.

## How much polynomial degree is necessary?

Choose $`s=\varepsilon\sqrt n`$ and $`R=s^{-1/4}`$. We have $`s\le n^{-\delta}`$, so eventually $`R\ge2`$ and $`t(1+R)\le1/8`$. Write $`B=40 n\varepsilon(1+R^2)`$. Then

```math
\begin{aligned}
B&=40\sqrt n(s+\sqrt s)=o(\sqrt n),\\
\log_2 R&\ge\alpha_\delta\log_2(1/\varepsilon).
\end{aligned}
```

The second line follows by bounding $`\log_2 n`$ by $`\log_2(1/\varepsilon)/(1/2+\delta)`$. Both estimates hold uniformly in the stated regime.

Let $`T_d`$ be the Taylor polynomial of $`p`$ about zero through degree $`d`$. It has real coefficients because $`p`$ is real on the interval. Cauchy's coefficient estimate and a geometric sum give, in the supremum norm on $`[-1,1]`$,

```math
\|p-T_d\|_\infty
\le\frac{2^E e^B R^{-d-1}}{1-1/R}.
```

Take $`d=\lfloor\sqrt n/(8a)\rfloor`$. If the error were at most $`1/8`$, then $`\|T_d\|_\infty\le9/8`$ and $`T_d(b)-T_d(-b)\ge5/8`$. Bernstein's polynomial inequality on $`[-1,1]`$ gives, for $`|v|\le1/2`$,

```math
|T_d'(v)|\le
\frac{d\|T_d\|_\infty}{\sqrt{1-v^2}}
\le2d.
```

The difference across the test points could then be at most $`4bd\le1/2`$, a contradiction. Thus the Cauchy bound exceeds $`1/8`$. Using $`R\ge2`$ yields

```math
E\gt(d+1)\log_2 R-B/\ln2-4.
```

Since $`d+1\gt\sqrt n/(8a)`$, the first term eventually exceeds twice the claimed lower bound, and the subtracted terms are $`o(\sqrt n)`$. This proves the theorem.

The shrinking brightness supplies the growing disk used here. At fixed brightness this choice of radius fails. The result gives a matching order for the [receiver](receiver.md) in the joint limit and leaves the best constant open.

## The polynomial inequality used above

For completeness, write $`f(\theta)=T_d(\cos\theta)`$. This real trigonometric polynomial has degree at most $`d`$. Put $`A=\|T_d\|_\infty`$. If $`d`$ is positive and $`|f'(\theta_0)|\gt dA`$, take a cosine of frequency $`d`$ and amplitude strictly between $`A`$ and $`|f'(\theta_0)|/d`$. Choose its phase to agree with $`f`$ in value and in the sign of the slope at $`\theta_0`$.

The difference of $`f`$ and the cosine has opposite signs at each consecutive pair of cosine extrema. It has at least one zero in each of the $`2d`$ open intervals per period. In the interval containing $`\theta_0`$, the steeper slope of $`f`$ forces a crossing in the reverse direction, requiring another zero on each side. This is impossible. Multiplying the difference by $`e^{id\theta}`$ gives a nonzero polynomial in $`e^{i\theta}`$ of degree at most $`2d`$. Hence $`|f'|\le dA`$, also immediate for constants. The chain rule gives the stated inequality.
