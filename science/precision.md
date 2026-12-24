# How close can the receiver get to direct interference?

[Model](model.md) · [Receiver](receiver.md) · [Resources](resources.md) · [Converse](converse.md)

A saving in Bell pairs would be less useful if it forced a large loss in precision. Here that loss can be made arbitrarily small by choosing two constants before the exposure.

## When the light can travel

Count plus and minus photons at a central station. Divide their total difference by $`n`$. The estimate is unbiased, and a geometric count of mean $`\mu`$ has variance $`\mu(1+\mu)`$. Thus before clipping,

```math
n\,\mathbb E_v[(\widehat v-v)^2]
=1+\varepsilon(1+v^2)/2.
```

The leading worst-case constant of one is optimal as $`n\to\infty`$ and $`\varepsilon\to0`$. Every source state is diagonal in the same normal-mode basis. Given the entire count string, one could sample any measurement's distribution on that basis state. This reduces even a joint measurement to a randomized estimator from counts.

For an interior parameter the log derivative of a geometric probability at $`k`$ with respect to its mean is $`(k-\mu)/[\mu(1+\mu)]`$. Independence gives Fisher information

```math
\begin{aligned}
I(v)&=Nt\sum_{s=\pm1}
\frac{1}{(1+sv)[1+t(1+sv)]}\\
&\le n/(1-v^2).
\end{aligned}
```

Choose a prior density $`\rho`$ proportional to $`\cos^2(\pi v/(2r))`$ on $`[-r,r]`$ for fixed $`0\lt r\lt1`$. It vanishes at the boundaries with finite $`J=\int(\rho')^2/\rho`$. Let $`S`$ be the log derivative of the joint density of counts and parameter. Integrating by parts gives

```math
\begin{aligned}
\mathbb E[(\widehat v-v)S]&=1,\\
\mathbb E[S^2]&=\mathbb E[I(v)]+J.
\end{aligned}
```

The estimate depends only on counts and independent randomness. The prior removes the boundary term. Geometric tails on this interior interval justify differentiation and summation for a clipped estimate, and the conditional count score has zero mean. Cauchy–Schwarz gives the [van Trees bound](../references/RELATED_WORK.md)

```math
R\ge [n/(1-r^2)+J]^{-1}.
```

Take the lower limit of $`nR`$ first, then let $`r`$ decrease to zero. This covers biased estimators.

## Tuning two settings

Fix $`0\lt\lambda\le1`$ and $`\kappa\gt0`$. For sufficiently large exposures use the [same receiver](receiver.md) with

```math
\begin{aligned}
m&=\lfloor\lambda/\varepsilon\rfloor,\\
L&=\lfloor N/m\rfloor,\\
K&=\lceil\kappa\sqrt n\rceil,\quad Q=K+1.
\end{aligned}
```

The expected photons per block tend to $`\lambda`$. The second setting controls the number of round trips. The basic schedule sets both to one.

**Exact leading risk of this family.** For any joint limit $`n\to\infty`$, $`\varepsilon\to0`$, the ideal estimator satisfies

```math
\lim nR=e^\lambda+
\frac{\pi^2 e^{2\lambda}}{\kappa^2\lambda^2}.
```

At zero visibility the risk reaches this asymptotic worst-case value. The first term reflects scoring just the one-photon sector. The second comes from the clock.

### The second Fourier moment

Condition on the empirical score $`x`$ and one eigenphase $`\theta`$ with $`\cos\theta=x`$. For grid angle $`\phi`$ put $`Z=\cos\phi`$, $`\alpha=\pi/Q`$ and $`d=2\sin^2(\alpha)/Q`$. The Fourier law gives

```math
\begin{aligned}
\mathbb E e^{i(\phi-\theta)}&=\cos\alpha,\\
\mathbb E e^{2i(\phi-\theta)}
&=\cos(2\alpha)\\
&\quad+d(1+e^{-iQ\theta}).
\end{aligned}
```

Shifting the padded sequence by two leaves one wraparound product of the end amplitudes, equal to $`d`$ before its phase. The ordinary lag-two sum is $`\cos(2\alpha)+d`$. To compute it, square the path adjacency acting on the $`K`$ unpadded sine amplitudes. The eigenvalue squared is $`4\cos^2\alpha`$. The diagonal contributes $`2-2d`$ and the two off-diagonals contribute twice the lag-two sum.

Since $`d=O(Q^{-3})`$, expanding $`Z^2=(1+\cos(2\phi))/2`$ gives uniformly, including after mixing the eigenphases,

```math
\begin{aligned}
\mathbb E[Z\mid x]&=x\cos\alpha,\\
\mathbb E[(Z-x)^2\mid x]
&=\alpha^2(1-x^2)+O(Q^{-3}).
\end{aligned}
```

The fourth power of the chord distance bounds the fourth power of the cosine error. Its expectation is

```math
\begin{aligned}
&6-8\cos\alpha+2\cos(2\alpha)\\
&\qquad+O(Q^{-3})=O(Q^{-3}).
\end{aligned}
```

### Sampling and clipping

Write $`c=\lambda e^{-\lambda}`$ and $`\beta=\pi^2/\kappa^2`$. Uniformly on the parameter interval, $`\log D=\varepsilon+O(\varepsilon^2)`$ with natural logarithm. From the block probabilities,

```math
\begin{aligned}
h(v)&=cv+o(1),\quad h'(v)=c+o(1),\\
\mathbb E_v Y^2
&=m\varepsilon[1+t(1-v^2)]D^{-m-1}\\
&=c+o(1),\quad n/L\to\lambda.
\end{aligned}
```

Thus $`n\,\mathrm{Var}_v(x)`$ tends uniformly to $`\lambda(c-c^2v^2)`$. In the squared error of $`Z-h(v)`$ the mixed term is exactly $`2(\cos\alpha-1)\mathrm{Var}_v(x)`$. Combining the sampling and clock errors gives

```math
\begin{aligned}
n\,\mathbb E_v[(Z-h(v))^2]
&=\lambda(c-c^2v^2)\\
&\quad+\beta(1-c^2v^2)+o(1).
\end{aligned}
```

Projection can only decrease the error in score space. The inverse slope is uniformly $`1/c+o(1)`$. The right side is largest at zero, giving the upper bound after division by $`c^2`$.

At zero, $`\mathbb E_0 x^4=O(L^{-2})`$ by expanding the fourth power of the sum of independent bounded centered scores. The chord estimate gives $`\mathbb E_0 Z^4=O(L^{-2}+Q^{-3})`$. The second moment lost to clipping is at most $`\mathbb E_0 Z^4/h(1)^2=o(1/n)`$ since $`h(1)\to c\gt0`$. The mean value theorem gives equality to leading order at zero.

## Choosing a precision

For any fixed $`C\gt1`$ choose $`\lambda`$ so that $`e^\lambda\lt C`$, then choose

```math
\kappa\gt\frac{\pi e^\lambda}
{\lambda\sqrt{C-e^\lambda}}.
```

For example, $`\lambda=0.1`$ and $`\kappa=120`$ give a limiting factor about 1.189. Tighter targets can raise the Bell-pair prefactor substantially.

Since $`L\sim n/\lambda`$, substituting the actual sizes in the [resource formulas](resources.md) preserves the Bell-pair order in the sparse window. To retain this leading risk with digital approximation, require total error $`o(1/n)`$ in half diamond norm, for instance by adding a factor of $`n`$ in the precision budget denominator. An additive perturbation $`O(1/n)`$ to the final estimate itself changes risk by $`o(1/n)`$ by Cauchy–Schwarz.

Each target uses separate fixed settings. Whether a single bounded resource prefactor can attain the limiting factor one remains open. The [finite calculations](../verification/README.md) test the Fourier correction and several choices of settings.
