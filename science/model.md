# What the telescopes have to estimate

[Science guide](README.md) · [Receiver](receiver.md) · [Cost](resources.md) · [Precision](precision.md) · [Lower bound](converse.md)

Two stations collect light in matched temporal modes. In each slot the fields are equally bright. If their relative phase is calibrated, their mutual coherence determines the imbalance between constructive and destructive interference. We want one common **real, signed visibility** $`v\in[-1,1]`$ for the whole exposure. For a complex source this model requires a known orientation of the coherence in the complex plane. A change of sign then exchanges the two outputs.

## Exact thermal source

In one slot write $`a,b`$ for the annihilation operators at Alice and Bob. In the normal modes

```math
c_\pm=(a\pm b)/\sqrt2
```

the state $`\gamma(v)`$ is a product of thermal states with mean occupations

```math
t=\varepsilon/2,\qquad
\mu_\pm=t(1\pm v).
```

A thermal mode of mean $`\mu`$ has probabilities

```math
\Pr(k)=\frac{1}{1+\mu}
\left(\frac{\mu}{1+\mu}\right)^k
```

for all nonnegative integers $`k`$. At zero mean the mode is vacuum. These independent geometric laws specify the full density operator in a basis independent of $`v`$. In the site basis the means are both $`t`$ and $`\langle a^\dagger b\rangle=tv`$. Thus $`\varepsilon`$ is the **total** brightness per slot. This is the real, equal-intensity case of [thermal interferometry](../references/RELATED_WORK.md).

There are $`N`$ independent slots and $`n=N\varepsilon`$ expected photons. The experiment starts with $`\gamma(v)^{\otimes N}`$, known $`N,\varepsilon`$, and no classical photon records. Fluctuations of the total count are included. A thermal pair is separable across sites. Each thermal mode is a Gaussian mixture of coherent states, as one can check by integrating the Poisson number probabilities over an exponential intensity and a uniform phase. A balanced beam splitter maps each product of coherent states to another product. The Bell pairs below are a separate resource.

## Rules and risk

The stations may use arbitrary local quantum instruments, local memories, a common phase convention, shared randomness and interactive classical communication (LOCC). They start with $`E`$ standard Bell pairs independent of the light. There is no other shared entanglement or quantum link. A fresh pair is charged even if some protocols could leave it unused. Local operations can mix the vacuum and occupied sectors. The [implementation](resources.md) spells out the optical interface, storage, classical communication and local gates.

Alice outputs a real estimate on every trial. Clipping to the physical interval can only improve squared loss. For a protocol define

```math
R=\sup_{|v|\le1}
\mathbb E_v[(\widehat v-v)^2].
```

This is a uniform risk over the entire interval, including its endpoints. Knowing that $`|v|\le 1/\sqrt n`$ would invalidate the problem. In that smaller interval the constant zero already achieves risk at most $`1/n`$.

## Resource theorem

Fix $`\delta\gt0`$. Take $`n\to\infty`$ along exposures satisfying

```math
0\lt\varepsilon\le n^{-1/2-\delta}.
```

For any **fixed** $`C\gt1`$ let $`E_C`$ denote the least integer supply that permits $`R\le C/n`$. Then for all sufficiently large exposures,

```math
E_C=\Theta_{C,\delta}\big(
\sqrt n\log_2(1/\varepsilon)\big).
```

The [receiver](receiver.md) attains the order for a fixed risk constant by comparing a superposition of time blocks. [Tuning the receiver](precision.md) gives any prescribed constant above one, which is the asymptotic minimax benchmark for bringing both beams together. The [converse](converse.md) proves the entanglement lower bound for **every** fixed finite risk constant, even with unlimited local memory. It applies also to the specified relaxation to measurements with positive partial transpose.

The sparse limit concerns the number of expected photons as well as the brightness. For example, $`\varepsilon=n^{-1}`$ and $`N=n^2`$ qualify for $`\delta=1/2`$. An exposure at constant brightness with growing duration eventually leaves this window. The best leading Bell-pair coefficient and the cost in that latter limit remain open.
