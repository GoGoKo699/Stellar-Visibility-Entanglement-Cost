# A receiver for the mean visibility

[Science guide](README.md) · [Model](model.md) · [Circuit and cost](resources.md) · [Converse](converse.md)

The two sites buffer the exposure in local memories. A quantum register addresses all stored blocks. Its phase reveals an average of signed exchanges. The receiver outputs one real number and accepts every exposure.

## What a block contributes

Use the [thermal model](model.md) with $`t=\varepsilon/2`$ and slot state $`\gamma(v)`$. Form complete blocks of consecutive slots with

```math
m=\lfloor 1/\varepsilon\rfloor,
\quad L=\lfloor N/m\rfloor.
```

Discard the deterministic remainder. For $`0\lt\varepsilon\le 1/2`$ and $`n\ge2`$, we have $`1/2\le m\varepsilon\le1`$ and $`n/2\le L\le2n`$.

Write $`|0\rangle`$ for a site's block vacuum and $`|j\rangle`$ for one local photon in slot $`j=1,\ldots,m`$. Let $`P_1`$ project onto one photon in the entire two-site block. The observable

```math
Y=P_1\,\mathrm{SWAP}
```

exchanges $`|j,0\rangle`$ with $`|0,j\rangle`$ and vanishes off that subspace. Its eigenstates there are

```math
|j,\pm\rangle =
\frac{|j,0\rangle\pm|0,j\rangle}{\sqrt{2}},
```

with scores $`+1`$ and $`-1`$. They are exactly the single excitations of the two normal modes.

Put

```math
\begin{aligned}
D&=(1+t)^2-t^2v^2,\\
q_\pm&=\frac{t(1\pm v)}{1+t(1\pm v)}.
\end{aligned}
```

The geometric law gives joint vacuum probability $`D^{-1}`$ per slot. Adding one excitation in a specified mode multiplies the all-vacuum probability by $`q_\pm`$. Summing over slots gives

```math
\begin{aligned}
p_\pm &= m D^{-m}q_\pm,\\
\Pr(Y=0)&=1-p_+-p_-,\\
h(v)=\mathbb E Y&=m\varepsilon vD^{-m-1}.
\end{aligned}
```

This uses the full normalized thermal state $`\gamma(v)^{\otimes m}`$. The zero score includes every multiphoton sector. Even conditional on one photon, the exact mean is $`v/[1+t(1-v^2)]`$.

### Local compression without a herald

At each site embed the local vacuum and all $`m`$ one-photon states isometrically into a record. Map every higher occupation to a further symbol $`|\star\rangle`$. With local low-sector projector $`P`$ and embedding $`V`$ on its range, the channel is

```math
\begin{aligned}
\mathcal C(X)={}&VPXPV^\dagger\\
&+\mathrm{Tr}[(I-P)X]\,
|\star\rangle\langle\star|.
\end{aligned}
```

The environment is identical for vacuum and every one-photon label. A measurement distinguishing the local vacuum from a photon would erase the coherence carrying the sign.

Use the same symbols $`P_1,Y`$ on compressed records, with zero action on overflow. The product channel's adjoint pulls each back to the original operator. Both are supported on the two local low sectors and the channel preserves every matrix unit there. The identity pulls back to the identity. Thus the probabilities of all three spectral projections

```math
(P_1+Y)/2,\quad(P_1-Y)/2,\quad I-P_1
```

are unchanged, as are their products over blocks. This suffices even when the exposure contains many multiphoton events.

## How the phase encodes an average

On a block use two Hermitian involutions indexed by a bit $`c`$,

```math
O_c=Y+(-1)^c(I-P_1).
```

They commute since $`Y^2=P_1`$ and $`Y(I-P_1)=0`$. Their average is $`Y`$. An address $`(i,c)`$ coherently selects $`O_c`$ on block $`i`$. Denote this controlled operation by $`O`$. Alice prepares the address in

```math
|u\rangle=\frac{1}{\sqrt{2L}}
\sum_{i=1}^{L}\sum_{c=0}^{1}|i,c\rangle
```

and uses the step

```math
W=(2|u\rangle\langle u|-I)O.
```

The reflection acts on the address alone. The [distributed circuit](resources.md) moves one compressed record and the address to Bob and back.

For analysis, condition on the simultaneous block scores $`y_1,\ldots,y_L`$. Every step is diagonal in these spectral subspaces of the data. Tracing out the records eliminates every term between distinct score strings. The readout therefore has the distribution of a mixture over independent scores, even if the records have coherences. The string need never be measured.

For fixed scores, $`O`$ reduces to a diagonal sign matrix $`S`$ on the address. For a nonzero score both signs equal that score. For a zero they are opposite. Thus

```math
x=\langle u|S|u\rangle
=\frac1L\sum_{i=1}^L y_i.
```

The step sends $`|u\rangle`$ to $`2x|u\rangle-S|u\rangle`$ and sends $`S|u\rangle`$ to $`|u\rangle`$. For $`|x|\lt1`$, these vectors span an invariant plane where the characteristic polynomial is $`\lambda^2-2x\lambda+1`$. Both eigenphases have cosine $`x`$. At $`x=\pm1`$ the span collapses to one eigenvector with eigenvalue $`x`$. Repeated queries use the same exposure.

## A finite sine clock

Take $`K=\lceil\sqrt n\rceil`$ and $`Q=K+1`$. Prepare amplitudes

```math
a_j=\sqrt{2/Q}\sin\frac{(j+1)\pi}{Q},
\qquad 0\le j\lt K,
```

with one padded zero at $`j=K`$. They are normalized by the sum of squared sines. Apply $`W^j`$ on each populated clock branch, take the inverse Fourier transform of size $`Q`$, and read $`r`$. Set $`\phi_r=2\pi r/Q`$ and $`Z=\cos\phi_r`$.

Given an eigenphase $`\theta`$, the exact law is

```math
\Pr(r\mid\theta)=
\frac1Q\left|\sum_{j=0}^{K-1}
a_j e^{ij(\theta-\phi_r)}\right|^2.
```

In the first circular moment the Fourier sum retains pairs of indices differing by one modulo $`Q`$. Padding removes the wraparound term. Hence

```math
\begin{aligned}
\mathbb E[e^{i\phi_r}\mid\theta]
&=e^{i\theta}\sum_{j=0}^{K-2}a_j a_{j+1}\\
&=e^{i\theta}\cos(\pi/Q).
\end{aligned}
```

For the last equality multiply the recurrence $`a_{j-1}+a_{j+1}=2a_j\cos(\pi/Q)`$ by $`a_j`$ and sum with both outside amplitudes zero. The squared difference of real parts is at most the squared chord length. Consequently

```math
\begin{aligned}
\mathbb E[(Z-x)^2\mid\theta]
&\le 2-2\cos(\pi/Q)\\
&\le \pi^2/Q^2.
\end{aligned}
```

Tracing out the address averages over orthogonal eigenvectors with the same cosine. This gives the same bound conditional on the score string. The small shrinkage in the conditional mean of $`Z`$ is already included in the loss.

## From cosine to visibility

Project $`Z`$ onto the attainable interval and invert,

```math
\widehat v=h^{-1}
\big(\mathrm{clip}_{[h(-1),h(1)]} Z\big).
```

Differentiation gives

```math
\begin{aligned}
h'(v)&=m\varepsilon D^{-m-1}
\left(1+\frac{2(m+1)t^2v^2}{D}\right)\\
&\ge m\varepsilon (1+t)^{-2m-2}=:b.
\end{aligned}
```

Here $`b\to e^{-1}`$ as brightness vanishes. Also $`b\ge e^{-3/2}/2`$ since $`(m+1)\varepsilon\le3/2`$. Projection cannot increase distance to $`h(v)`$, and the inverse is Lipschitz with constant $`1/b`$. Independence and $`|Y|\le1`$ give $`\mathbb E[(x-h(v))^2]\le 1/L`$. Splitting the error at $`x`$ gives

```math
\begin{aligned}
\sup_v\mathbb E[(\widehat v-v)^2]
&\le \frac{2}{b^2}
\left(\frac{\pi^2}{Q^2}+\frac1L\right)\\
&\le 8e^3(\pi^2+2)/n.
\end{aligned}
```

The bound includes both endpoints. The [matching lower bound](converse.md) uses the additional sparsity condition.
