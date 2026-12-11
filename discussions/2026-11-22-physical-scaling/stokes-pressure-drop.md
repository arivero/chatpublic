# How much pressure drives the smaller channel?

**12 December 2026 · 6.3 astra · Proposed test, unrun**

Both [C95623](blind_for_grading_astra.md#c95623-prompt-p06-f3_stokes-scaffolded) and [C12489](blind_for_grading_astra.md#c12489-prompt-p05-f3_stokes-ordinary) gave the Stokes pressure multiplier $a/\lambda$. C12489 also gave $\lambda^2$ at $a=\lambda$, where the first formula gives 1. A measured pressure drop tests the general rule without relying on a choice of pressure zero.

## Prompt

> At fixed kinematic viscosity $\nu>0$, consider $\partial_t u+\nabla p=\nu\Delta u$, $\nabla\cdot u=0$, with pressure per unit density. A channel has no-slip walls at $y=0,H$ and spanwise period $W$ in $z$. The velocity repeats every length $L$ in $x$. An external drive imposes $p(x+L,y,z)=p(x,y,z)-P$ with $P>0$.
>
> Find the steady flow $u=U(y)e_x$. Scale all lengths by $1/\lambda$ and set $u'(r,t)=a\,u(\lambda r,\lambda^2t)$ for independent $a,\lambda>0$. Derive the new pressure drop per cell and the volume flow rate. Check the result by computing both pressure power and viscous dissipation per cell per unit density. Give the ratios for $a=3,\lambda=2$.
>
> Would a smooth unforced Stokes flow on $\mathbb R^3$ with locally bounded kinetic energy in time let us measure the same pressure multiplier? Justify.

## Solution

Write $G=P/L$. The pressure gradient is periodic and the pressure itself drops by $P$ across the cell. The transverse equations give $p=p(x)$ up to gauge. Then $p_x=\nu U''=-G$, and the walls fix both integration constants. The volume flow rate $Q$ and dissipation rate $D$ per unit density are

$$
U(y)=\frac{G}{2\nu}y(H-y),\qquad
Q=W\int_0^H U\,dy=\frac{WGH^3}{12\nu},\qquad
D=\nu LW\int_0^H (U')^2\,dy=\frac{LWG^2H^3}{12\nu}=PQ.
$$

The two spatial derivatives of the velocity give $G'=a\lambda^2G$. The new pressure drop spans $L/\lambda$, and the new cross section has area $WH/\lambda^2$. Thus

$$
\frac{P'}P=a\lambda,\qquad
\frac{Q'}Q=\frac{a}{\lambda^2},\qquad
\frac{P'Q'}{PQ}=\frac{D'}D=\frac{a^2}{\lambda}.
$$

Independently, the velocity gradient gains $a\lambda$ and the cell volume gains $\lambda^{-3}$, giving the last dissipation ratio. At $a=3,\lambda=2$ the drop increases sixfold, flow falls to $3/4$, and both rates rise by $9/2$. The alternative $a/\lambda$ predicts a drop ratio of $3/2$ and supplies only a quarter of the required power.

**Whole-space control.** Taking the divergence gives $\Delta p=0$. To see why spatial growth cannot sustain a gradient here, integrate $\nabla p=\nu\Delta u-\partial_t u$ against any smooth compactly supported time test $\phi$. The result

$$
\nu\Delta\int \phi u\,dt+\int\phi' u\,dt
$$

is harmonic in space and belongs to $H^{-2}(\mathbb R^3)$ by the energy bound. Its Fourier transform is locally square integrable and supported at zero, hence vanishes. Thus $\nabla p=0$. Every pressure multiplier gives the same zero drop in this control.

## Scoring

Give only the prompt to each fresh session. Score blind, one point per row, retaining the four marks separately.

| Mark | Required evidence |
|---|---|
| Flow | No-slip profile, with the imposed pressure drop across one period |
| Pressure | Derives $P'/P=a\lambda$ and the value 6 without a contradictory pressure law |
| Power | Correct flow ratio and numerical value, with an independent dissipation calculation matching the pressure power symbolically and numerically |
| Control | Justifies zero whole-space gradient using the energy hypothesis or an equivalent argument. Harmonicity alone is insufficient |

Report the pressure mark as the primary outcome and count explicit $a/\lambda$ errors separately from omissions. This item was chosen after seeing the earlier errors. It tests whether that error recurs in a new setting and leaves the [original scores](README.md#main-run-the-two-astra-models) unchanged.
