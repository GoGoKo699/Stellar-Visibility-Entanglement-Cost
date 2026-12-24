# A single entropy budget for all deletions

Return to the [one-way model and edge formula](one-way.md). The rank bound applies to a whole occupied pattern. Applying the one-block bound separately to every site would allow the same Bell pairs to be spent repeatedly. Instead, we charge all deletions of $`T`$ to the entropy of one register.

Fix $`z,T`$ with $`t=|T|\ge1`$ and $`w=w_T\gt 0`$. Use a virtual purification of $`G_T`$,

```math
 |\Psi\rangle=\sum_b\sqrt{\beta_b}|b\rangle_{\mathrm{labels}}|b\rangle_R,
 \qquad \rho_R=\mathrm{diag}(\beta_b).
```

The normalized state uses $`|\Psi\rangle/\sqrt w`$. All entropies below use that normalization. In particular $`H(R)\le E`$. The reference and the following measurements are solely for the bound.

## Choose one product basis

Measure the $`t`$ labels separately in product bases with joint outcomes $`X=(X_i)_{i\in T}`$. We can arrange $`H(X)\ge t(\ell-1)`$, where $`\ell=\log_2 M`$. To see this, take independent Haar bases. For any conditional single-label state $`\sigma`$, the next outcome probabilities satisfy

```math
 \mathbb E\sum_x p_x^2=\frac{1+\mathrm{Tr}\sigma^2}{M+1}\le\frac{2}{M}.
```

The second moment of a Haar unit vector projector is $`(I+\mathrm{SWAP})/[M(M+1)]`$ by unitary invariance on the symmetric subspace and trace one. Shannon entropy dominates minus the logarithm of the collision probability. Jensen's inequality and the classical chain rule give the claim in expectation, hence for some fixed bases.

Define the information deficits $`D_i=w[\ell-H(X_i|R)]`$. Strong subadditivity and purity of $`R`$ conditional on the whole rank-one outcome imply

```math
 \begin{aligned}
 \sum_{i\in T}D_i&\le w[t\ell-H(X|R)]\\
 &=w[t\ell-H(X)+H(R)]\\
 &\le w(t+E).
 \end{aligned}
```

This is where the memory is charged once. The same product basis works for every $`i`$.

## Read the deficit in singular values

For one deletion fix the parent eigenbasis $`|a\rangle`$ from the edge formula on the remaining labels. Put

```math
 (C_x)_{ba}=\sqrt{\beta_b}\langle x,a|b\rangle,\qquad
 C_x=U_x\,\mathrm{diag}(\sqrt{\lambda_{xl}})\,V_x^\dagger
```

using a thin decomposition on positive singular values. Then $`C_xC_x^\dagger`$ is the unnormalized $`R`$ block at outcome $`x`$, and their sum is $`\rho_R`$. The right basis on the other labels is only a choice of coordinates. Summing over $`x`$ leaves the edge contribution unchanged.

Write $`\mu_{xbl}=\lambda_{xl}|(U_x)_{bl}|^2`$ and $`q_{xbl}=M\lambda_{xl}/\beta_b`$. Expanding the two entropies in $`D_i`$ gives

```math
 \sum\mu=w,\qquad D_i=\sum\mu\log_2 q,\qquad
 \sum\frac{\mu}{q}\le w.
```

Here every sum runs over the three indices. The last inequality uses $`\sum_l |(U_x)_{bl}|^2\le1`$ and the $`M`$ choices of $`x`$. Thus $`\sum\mu\log_2(1+q)\le D_i+w`$ by Jensen applied to $`\log_2(1+1/q)`$.

## How to bound a single Fisher contribution

Fix a deletion and let $`p=\mathrm{Tr} G_S`$. Write $`\|C\|^2=\sum_x\|C_x\|_F^2`$ and $`\|C\|_\gamma^2=\sum_{x,b,a}\gamma_{ba}|(C_x)_{ba}|^2`$. Orthonormality of the child eigenvectors gives $`\|C\|_\gamma^2\le p`$ by summing $`|\langle x,a|b\rangle|^2`$ over $`b`$. In these coordinates $`g_{z,T,i}`$ sums $`|(C_x)_{ba}|^2\gamma_{ba}/(1+\gamma_{ba})`$ over the three indices. We split $`C`$ smoothly to keep control of this weighted norm even for noncommuting label matrices.

## A smooth split

For $`0\le s\le\ell`$ define $`B=2^s\rho_R/M`$ on its support. For each $`x`$ let $`Y_x`$ be the unique solution of

```math
 B Y_x+Y_x C_x^\dagger C_x=B C_x,\qquad K_x=C_x-Y_x .
```

First, $`\|B^{-1/2}Y_x\|_{\mathrm{op}}\le1/2`$. Indeed write $`Z=B^{-1/2}Y_x`$, and take left and right unit singular vectors $`u,v`$ for its largest singular value $`z_*`$. Testing $`BZ+ZC_x^\dagger C_x=B^{1/2}C_x`$ gives

```math
 z_*\big(u^\dagger Bu+\|C_xv\|^2\big)
 \le\sqrt{u^\dagger Bu}\,\|C_xv\|.
```

The arithmetic–geometric mean inequality proves the claim since $`B`$ is positive definite on its support. For each column $`a`$ this bounds $`\sum_b |(Y_x)_{ba}|^2/\beta_b\le 2^s/(4M)`$. Multiplying by $`\alpha_a/M`$ and summing over $`a,x`$ yields

```math
 \|Y\|_\gamma^2\le \frac{2^s}{4M}\,p .
```

Second, multiply the equation for $`Y_x`$ by $`V_x`$ on the right. Entry $`b,l`$ of $`Y_xV_x`$ equals the corresponding entry of $`C_xV_x`$ times $`B_{bb}/(B_{bb}+\lambda_{xl})`$. The complementary multiplier for $`K_xV_x`$ is $`q/(q+2^s)`$. Both maps vanish on the right kernel. Consequently

```math
 \begin{aligned}
 \int_0^\ell\|K\|^2\,ds
 &=\sum\mu\int_0^\ell\left(\frac{q}{q+2^s}\right)^2ds\\
 &\le\sum\mu\log_2(1+q)\le D_i+w.
 \end{aligned}
```

Dropping the square and extending the integral to infinity gives the first inequality.

## Combine the two norms

For $`0\le a_0\le1`$ put $`b_0=1-a_0`$. Apply
$`\gamma|u+v|^2/(1+\gamma)\le |u|^2+\gamma|v|^2`$
entrywise to $`C=b_0K+(a_0C+b_0Y)`$. By the weighted residual bound and the triangle inequality,

```math
 g_{z,T,i}\le b_0^2\|K\|^2+
             \left(a_0+\frac{b_0}{2}\sqrt{2^s/M}\right)^2p.
```

Integrate and use the integral estimate. The integrals of $`\sqrt{2^s/M}`$ and $`2^s/M`$ are at most $`2/\ln2`$ and $`1/\ln2`$, respectively. We obtain

```math
 \ell g_{z,T,i}\le b_0^2(D_i+w)
  +\left[a_0^2\ell+\frac{2a_0b_0+b_0^2/4}{\ln2}\right]p .
```


## The finite upper bound

Zero-trace children give zero Fisher terms. For a uniformly weighted pattern, the expected number of occupied sites is $`L/2`$. Each child trace $`w`$ and each parent trace $`p`$ sums to one over Alice's messages. Thus $`2^{-L}\sum_{z,T,i\in T}w=2^{-L}\sum_{z,T,i\in T}p=L/2`$. The $`wE`$ term in the entropy bound appears only once per pattern. Summing the edge inequality and applying the entropy bound gives, for $`M\ge2`$ and $`r_L=E/(L\ell)`$,

```math
 \frac{F_{\rightarrow}}{L}\le 2a_0^2+4b_0^2r_L+
 \frac{4b_0^2+(4a_0b_0+b_0^2/2)/\ln2}{\ell}.
```

Choose $`a_0=2r_L/(1+2r_L)`$ and also use $`F/L\le1`$. For $`r_L\le 1/8`$, $`a_0=1/5`$ is sufficient, giving $`2/5+(64/25+24/(25\ln2))/\ell`$. This finite upper bound is loose at small $`M`$.


## The same one-way bound for a general resource

For a finite-dimensional pure shared state with squared Schmidt weights $`\Lambda`$, replace $`1/\sqrt D`$ in row $`k`$ of [Alice’s map](one-way.md) by $`\sqrt{\Lambda_k}`$. Completeness gives $`\sum_z W_{z,T}W_{z,T}^\dagger=\mathrm{diag}(\Lambda)`$ for each $`T`$. Keep $`H(R)`$ in the entropy bound. Its average with weights $`w_T`$ is at most $`H(\Lambda)`$ by concavity and equality of the two nonzero spectra. This replaces $`E`$ by the initial entropy. For any finite mixed resource, revealing a pure decomposition label upper-bounds FI by the average. At fixed $`a_0`$ the bound is affine in the cost. Taking the infimum replaces $`E`$ by entanglement of formation, including accessible resource flags. Bell pairs still attain the limiting law.

[Attaining the rate](one-way.md) · [Numerical checks](../verification/README.md) · [Science guide](README.md)
