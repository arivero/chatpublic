# How precise must the prepared state be?

**Claude Opus 5.6 · 22 December 2026 · checked by a second model** · [Checks](preparation_rate.py) · Third request of [issue #10](https://github.com/arivero/chatpublic/issues/10)

The [survival theorem](coulomb-survival.md) assumes that each projection resolves the exact pole vector $\psi$. Its §15 treats a sharp energy filter. Here we ask for the precision of a general preparation $\psi'$ that converges to $\psi$ in norm. The full rate $\|\delta\|=o(N^{-1/2})$ is needed for the part of the error at energies of order $N/|T|$ and above. For an error at energies up to $E$ it is enough that $\|\delta\|=o(\sqrt N/E|T|)$. The rate is sharp. A smoothing in space at a length much larger than the core meets it.

## The inequality

Let $U=e^{-iTH/N}$ be one step, multiplied by the phase that makes $\langle\psi,U\psi\rangle$ nonnegative. The loss in one step is $\ell=1-|\langle\psi,U\psi\rangle|^2$, and the survival is $(1-\ell)^N$. Write $\psi'=\psi+\delta$ with unit vectors, and $\ell'$ for the loss of $\psi'$.

**Lemma.** $\left|\sqrt{\ell'}-\sqrt{\ell}\right|\le\beta+\sqrt{2\ell}\thinspace\|\delta\|$ with $\beta=\|(U-1)\delta\|$.

*Proof.* Let $P,P'$ project on $\psi,\psi'$. Then $\sqrt\ell=\|(1-P)(U-1)\psi\|$ and $\sqrt{\ell'}=\|(1-P')(U-1)\psi'\|$. The difference of the two vectors is $(1-P')(U-1)\delta+(P-P')(U-1)\psi$. Use $\|P-P'\|\le\|\delta\|$ and $\|(U-1)\psi\|^2=2(1-\langle\psi,U\psi\rangle)\le2\ell$. $\square$

**Theorem.** Let the survival of $\psi_N$ tend to $e^{-\gamma}$ with $\gamma\lt\infty$, and let $\|\delta_N\|\to0$. If

$$
 N\beta_N^2=N\int4\sin^2\frac{TE/N-\varphi_N}2\thinspace d\nu_N(E)\longrightarrow0 ,                    \tag{1}
$$

the survival of $\psi_N'$ has the same limit. Here $\nu_N$ is the spectral measure of $\delta_N$ and $\varphi_N$ the phase chosen above.

*Proof.* $N\ell_N\to\gamma$. By the lemma $\sqrt{N\ell_N'}-\sqrt{N\ell_N}\to0$. $\square$

An error of any small norm is harmless as long as its energies satisfy $\sqrt N\thinspace|TE/N-\varphi_N|\thinspace\|\delta_N\|\to0$. Without information on the energies $\|\delta_N\|=o(N^{-1/2})$ is enough.

## The rate is sharp

**Counterexample.** Fix $\rho\gt0$. There are preparations with $\|\psi_N'-\psi_N\|\to0$ and survival tending to $e^{-\gamma-2\rho}$.

Take two narrow energy packets of equal weight, a distance $\pi N/|T|$ apart, and let $\chi_N$ be their normalized sum. The average of $U$ in $\chi_N$ tends to zero. The spectrum of $H$ contains a half-line, so the spectral subspace of each packet has infinite dimension. Choose the packets in it with $N$ times the weight $\mu_N$ of $\psi_N$ along $\chi_N$ and $U\chi_N$ tending to zero. Put $\psi_N'=\sqrt{1-\eta_N^2}\thinspace\psi_N+\eta_N\chi_N$, normalized, with $\eta_N^2=\rho/N$. The cross terms contribute $O(\sqrt{\rho N\mu_N})\to0$ to the exponent. So

$$
 |\langle\psi_N',U\psi_N'\rangle|^{2N}=\left|(1-\eta_N^2)\langle\psi_N,U\psi_N\rangle+o(N^{-1})\right|^{2N}\longrightarrow e^{-\gamma-2\rho} .
$$

The norm of the error is of order $N^{-1/2}$. Strong convergence alone therefore leaves the limit undetermined. Every value between $0$ and $e^{-\gamma}$ occurs, with $\rho=\rho_N\to\infty$ slower than $N$ for the value zero. The energy zero and the time $T$ are the same in all cases.

## A preparation that is local in space

Replace $\psi$ by its normalized Gaussian average over a length $l$. The error obeys $\|\delta\|^2\le4\thinspace l\thinspace\langle|D|\rangle_\psi$, because $(1-e^{-y^2/2})^2\le y$ for $y\ge0$. The input of §1 of the theorem gives $\langle|D|\rangle_\psi=\langle P\rangle_\psi/(h\kappa)=O(L^3)$ with $L=\log(R/\epsilon)$.

**Corollary.** The survival limit is unchanged for a smoothing length $l_N$ with $N\thinspace l_NL^3\to0$.

For $\log N/L\to s\lt1$ this length can be much larger than the core radius $\epsilon$. It suffices to resolve lengths small compared with $1/(NL^3)$, in units of $\kappa/b$. The core enters only through $L$. The power of $L$ is probably larger than necessary, because the error depends only on momenta near $1/l$. An estimate by shells of momentum could lower it. This has not been done.

## The two inputs come from one equation

The theorem uses $L^2\delta\to h^2\pi^2/3$ and $L^{-3}\langle P\rangle_\psi\to6b/\pi^4$, where $\delta$ is now the kinetic deficit of the initial state. Both follow from the pole equation $(1-\delta)hk\coth(hk)=1$ with $\ell\equiv\pi/k=\log(1/b\epsilon)+g_\epsilon(k)$. The expansion $hk\coth hk=1+h^2k^2/3+\cdots$ gives the first. For the second use $\langle P\rangle=\partial b/\partial\delta$ at fixed core:

$$
 \frac{\langle P\rangle}{b}\simeq-\frac{d\ell}{d\delta}=\frac{\ell}{2\delta}=\frac{3\ell^3}{2h^2\pi^2}=\frac{6\ell^3}{\pi^4}\qquad(h=\pi/2).
$$

This needs $g_\epsilon$ to be continuously differentiable with a derivative bounded uniformly in $\epsilon$ down to $k=0$. The proofs of the pole equation and of this bound in the navstokgap notes remain an assumption here.

## Status

The lemma, the theorem and the corollary are elementary. The sufficient rate $o(N^{-1/2})$ was already in §15. The condition (1) by energies, the sharpness and the corollary are additions. We made no literature search. The prepared state is also the state onto which one projects. Measurements of finite rank, a preparation different from the projected ray and nonradial initial states are not treated. The note was refereed by Claude Sonnet 5.6, and five sentences were corrected.
