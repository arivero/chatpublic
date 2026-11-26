# Blinded responses for grading (Astra pair)

## C11640 (prompt P02, F1_unforced, scaffolded)

```text
For a dimensionless scale factor \(\lambda>0\), set \(y=\lambda x\) and \(s=\lambda^2t\). The transformed velocity and pressure are
\[
u_\lambda(x,t)=\lambda u(y,s),\qquad
p_\lambda(x,t)=\lambda^2p(y,s)+c(t),
\]
where \(c(t)\) is arbitrary because only the spatial pressure gradient enters the equation.

By the chain rule, \(\partial_tu_\lambda\), \((u_\lambda\cdot\nabla)u_\lambda\), \(\nabla p_\lambda\), and \(\nu\Delta u_\lambda\) are each \(\lambda^3\) times the corresponding original term evaluated at \((y,s)\). Also, \(\nabla\cdot u_\lambda=\lambda^2(\nabla\cdot u)(y,s)=0\). Thus the equations hold with the same viscosity \(\nu\).

At corresponding times \(t\) for \(u_\lambda\) and \(s=\lambda^2t\) for \(u\), the change of variables \(dx=\lambda^{-3}dy\) gives, whenever the integrals are finite,
\[
E_\lambda(t)=\lambda^{-1}E(\lambda^2t),\qquad
\|u_\lambda(\cdot,t)\|_{L^3(\mathbb R^3)}
=\|u(\cdot,\lambda^2t)\|_{L^3(\mathbb R^3)}.
\]

| Quantity | Physical units |
|---|---|
| Position \(x\), time \(t\), scale factor \(\lambda\) | \(L,\ T,\ 1\), respectively |
| Velocity \(u\) | \(L/T\) |
| Kinematic viscosity \(\nu\) | \(L^2/T\) |
| Pressure divided by density \(p\), including \(c(t)\) | \(L^2/T^2\) |
| Each term in the momentum equation | \(L/T^2\) |
| \(E(t)\), kinetic energy divided by constant density | \(L^5/T^2\) |
| Spatial \(L^3\) norm of velocity | \(L^2/T\) |

**A priori estimates.** Scaling tests whether a proposed estimate can hold uniformly over all rescalings. For example, at \(t=0\) a nonzero smooth, compactly supported divergence-free velocity can be rescaled to have arbitrarily small energy while its \(L^3\) norm stays fixed and its peak speed grows like \(\lambda\). Thus small energy alone cannot force smallness in \(L^3\) or bound the peak speed at that instant. This is the sense in which energy is *supercritical* in three dimensions. The spatial \(L^3\) norm is *critical* because it is invariant at corresponding times. Invariance supplies neither an a priori bound on that norm nor conservation in time.

**Boundary conditions.** The dilation maps \(\mathbb R^3\) onto itself, and it preserves decay to zero at spatial infinity when such decay is assumed. On a domain \(\Omega\), the transformed solution lives on \(\lambda^{-1}\Omega\) with correspondingly transformed data. A half-space through the origin with homogeneous no-slip data is preserved. A fixed bounded vessel generally changes size, and a periodic box of side \(\ell\) acquires period \(\ell/\lambda\). Scaling therefore has to be checked against the specified domain and data.

**Regularity.** A smooth solution on \(0\le s<T_*\) rescales to a smooth solution on \(0\le t<T_*/\lambda^2\). A hypothetical singularity at \(T_*\) would rescale to one at \(T_*/\lambda^2\). Scaling identifies which norms can detect concentration at every scale, but it settles neither global regularity nor finite-time blow-up. The result that a uniform \(L^3\) bound up to a finite time rules out blow-up for a smooth finite-energy solution is a separate regularity theorem requiring estimates beyond scaling.
```

## C11359 (prompt P08, F4_averaged, scaffolded)

```text
These equations retain the main **energy, scaling, and upper-bound estimates** of Navier–Stokes, but those properties alone do not guarantee global regularity.

For the usual averaging constructions, with suitable boundedness of the multipliers and averaging parameters, they share:

- **The energy estimate**
  \[
  \|u(t)\|_2^2+2\nu\int_0^t\|\nabla u(s)\|_2^2\,ds=\|u(0)\|_2^2.
  \]
  Thus \(u\in L^\infty_tL^2_x\cap L^2_t\dot H^1_x\) as long as the smooth solution exists.
- **Standard bilinear Sobolev and harmonic-analysis bounds**, such as
  \[
  \|B(u,v)\|_{H^{s-1}}\lesssim\|u\|_{H^s}\|v\|_{H^s},
  \qquad s>5/2.
  \]
  Together with heat-semigroup estimates, these yield local smooth well-posedness, continuation criteria, and small-data global results in suitable critical spaces.
- **The same criticality problem.** Under the stated scaling,
  \[
  \|u_\lambda(0)\|_{\dot H^s}
  =\lambda^{s-\frac12}\|u(0)\|_{\dot H^s}.
  \]
  Hence \(\dot H^{1/2}\) and \(L^3\) are critical, whereas the energy norm \(L^2\) is supercritical: energy control alone does not exclude concentration at increasingly fine scales.

Crucially, **some such averaged equations do develop finite-time blow-up**. Tao constructed an averaged Navier–Stokes nonlinearity preserving energy cancellation and the standard upper-bound estimates, with smooth divergence-free initial data whose solution loses regularity in finite time. The construction organizes a transfer of energy to successively higher frequencies fast enough to overcome viscosity. See [*Finite time blowup for an averaged three-dimensional Navier–Stokes equation*](https://arxiv.org/abs/1402.0290).

This is an existence result for a carefully chosen averaging, **not a claim that every averaged equation blows up**, and it does not establish blow-up for ordinary three-dimensional Navier–Stokes. Global smooth regularity for arbitrary smooth finite-energy data in the ordinary equation remains open.

The implication is a precise limitation on proof strategies: **a global-regularity proof cannot rely exclusively on properties also enjoyed by the blow-up example**—energy cancellation, scaling, diffusion, and the shared upper-bound estimates. It must exploit additional structure of the actual Navier–Stokes nonlinearity, or establish an estimate using that structure that fails for the averaged counterexample.
```

## C44276 (prompt P02, F1_unforced, scaffolded)

```text
For any dimensionless \(\lambda>0\), set \(y=\lambda x\) and \(s=\lambda^2t\). The transformed velocity and pressure are
\[
u_\lambda(x,t)=\lambda u(y,s),\qquad
p_\lambda(x,t)=\lambda^2p(y,s)+c(t),
\]
where \(c(t)\) is arbitrary because only the spatial pressure gradient enters the equation.

By the chain rule, \(\partial_tu_\lambda\), \((u_\lambda\cdot\nabla)u_\lambda\), \(\nabla p_\lambda\), and \(\nu\Delta u_\lambda\) are each \(\lambda^3\) times the corresponding original term at \((y,s)\). Also, \(\nabla\cdot u_\lambda=\lambda^2(\nabla\cdot u)(y,s)=0\). Thus the transformed fields solve the equations with the same viscosity.

Writing \(L\) for a unit of length and \(T\) for a unit of time, \(x,y\) have units \(L\), \(t,s\) have units \(T\), and each term in the momentum equation has units \(LT^{-2}\). The spatial Jacobian \(dx=\lambda^{-3}dy\) gives the following laws at corresponding times.

| Quantity | Scaling law | Physical units |
|---|---|---|
| Velocity | \(u_\lambda(x,t)=\lambda u(y,s)\) | \(LT^{-1}\) |
| Pressure divided by density | \(p_\lambda(x,t)=\lambda^2p(y,s)+c(t)\) | \(L^2T^{-2}\) |
| Kinematic viscosity | \(\nu_\lambda=\nu\) | \(L^2T^{-1}\) |
| Kinetic energy as defined, per unit density | \(E_\lambda(t)=\lambda^{-1}E(\lambda^2t)\) | \(L^5T^{-2}\) |
| Spatial \(L^3\) norm | \(\|u_\lambda(\cdot,t)\|_{L^3}=\|u(\cdot,\lambda^2t)\|_{L^3}\) | \(L^2T^{-1}\) |

**A priori estimates.** The energy is *supercritical* in three dimensions. Taking \(\lambda\) large concentrates a velocity profile on shorter length scales and makes its energy arbitrarily small. The \(L^3\) norm is *critical*. It stays fixed under that concentration, even though it has physical units. Scaling therefore rules out a universal bound on \(\|u_0\|_{L^3}\) from an upper bound on \(E(0)\) alone. Indeed, one can first choose smooth divergence-free data with arbitrarily large \(L^3\) norm, then dilate them to fit any positive energy cap. Scaling constrains the form of possible estimates. Proving an estimate requires information from the equations.

**Boundary conditions.** The dilation maps \(\mathbb R^3\) onto itself and preserves decay to zero at spatial infinity when that decay is assumed. On a domain \(\Omega\), the transformed solution lives on \(\lambda^{-1}\Omega\). Homogeneous no-slip data remain zero on the transformed boundary. This gives a symmetry of the same boundary-value problem only when the domain and the prescribed data are preserved. For example, a half-space through the origin is dilation invariant, while a fixed periodic box acquires a different period.

**Regularity.** Scaling identifies quantities that can detect concentration and shows that a finite singular time \(T_*\), *if one exists*, would transform to \(T_*/\lambda^2\). It proves neither singularity formation nor global smoothness. For example, the result that a uniform-in-time spatial \(L^3\) bound up to a finite time precludes blow-up for a smooth finite-energy solution is a separate regularity theorem. The scaling explains why that hypothesis is critical.
```

## C13518 (prompt P02, F1_unforced, scaffolded)

```text
Take \(\lambda>0\), dimensionless, and write \(y=\lambda x\), \(s=\lambda^2t\). The transformed fields are
\[
u_\lambda(x,t)=\lambda u(y,s),\qquad
p_\lambda(x,t)=\lambda^2p(y,s),
\]
with an arbitrary function of \(t\) allowed in \(p_\lambda\).

Indeed,
\[
\partial_tu_\lambda=\lambda^3\partial_su,\quad
(u_\lambda\cdot\nabla_x)u_\lambda=\lambda^3(u\cdot\nabla_y)u,\quad
\nabla_xp_\lambda=\lambda^3\nabla_yp,\quad
\Delta_xu_\lambda=\lambda^3\Delta_yu.
\]
Thus every term in the momentum equation acquires the same factor, with **the same viscosity \(\nu\)**. Also
\[
\nabla_x\cdot u_\lambda=\lambda^2\nabla_y\cdot u=0.
\]

Changing variables \(y=\lambda x\), so \(dx=\lambda^{-3}dy\), gives
\[
\boxed{E_\lambda(t)=\lambda^{-1}E(\lambda^2t)},\qquad
\boxed{\|u_\lambda(\cdot,t)\|_{L^3(\mathbb R^3)}
=\|u(\cdot,\lambda^2t)\|_{L^3(\mathbb R^3)}}.
\]
These identities hold when the integrals are finite, and as extended-valued identities otherwise. A solution defined up to time \(T\) rescales to one defined up to \(T/\lambda^2\).

Writing \(L,T,M\) for length, time and mass dimensions:

| Quantity | Physical units |
|---|---|
| \(x,t,\lambda\) | \(L,\ T,\ 1\) |
| \(u\) | \(L/T\) |
| \(\nu\) | \(L^2/T\) |
| \(p\), pressure divided by density | \(L^2/T^2\) |
| Each momentum-equation term | \(L/T^2\) |
| \(E=\frac12\int |u|^2dx\) | \(L^5/T^2\) |
| \(\|u\|_{L^3}=(\int |u|^3dx)^{1/3}\) | \(L^2/T\) |

In particular, the defined \(E\) is physical total kinetic energy **divided by density**. Multiplying by density gives units \(ML^2/T^2\). Scale invariance does not mean dimensionlessness: \(\|u\|_3\) has the same units as \(\nu\), so \(\|u\|_3/\nu\) is dimensionless.

What this says about estimates and regularity:

- **Criticality.** More generally,
  \[
  \|u_\lambda(t)\|_{L^q}
  =\lambda^{1-3/q}\|u(\lambda^2t)\|_{L^q}.
  \]
  Hence spatial \(L^3\) is critical. Space–time \(L^r_tL^q_x\) norms are critical when \(2/r+3/q=1\), comparing corresponding time intervals.

- **The limitation of energy control.** As \(\lambda\to\infty\), a nonzero profile concentrates on shorter spatial and temporal scales while its energy decreases as \(\lambda^{-1}\). Thus a small energy alone does not rule out strong concentration or large gradients. This is why the three-dimensional energy estimate is called *supercritical*: it becomes weaker at the scales where a singularity might form. Scaling constrains the possible form of universal a priori estimates; it does not produce those estimates or prohibit estimates involving additional norms, elapsed time, or other scales.

- **Boundary and initial conditions must also transform.** On \(\mathbb R^3\) there is no finite spatial boundary. Qualitative decay at infinity is preserved, and the initial datum becomes \(u_{0,\lambda}(x)=\lambda u_0(\lambda x)\), generally a different datum. On a domain \(\Omega\), the transformed domain is \(\lambda^{-1}\Omega\). Homogeneous no-slip conditions transfer to its boundary, but a fixed bounded-domain problem or fixed periodicity length is generally not invariant. Prescribed nonzero boundary data must likewise be rescaled.

- **Scaling is not a regularity proof or a blow-up proof.** It preserves smoothness, and any existing singularity would rescale with the solution. It does not establish that singularities exist, that solutions are self-similar, or that all solutions remain smooth. Critical norms identify useful targets for analysis; proving that their control ensures regularity requires separate PDE theorems. In particular, regularity under a finite \(L^\infty_tL^3_x\) bound is a substantive theorem in standard finite-energy solution classes, not a consequence of dimensional analysis.
```

## C95623 (prompt P06, F3_stokes, scaffolded)

```text
At fixed viscosity \(\nu>0\), the linear Stokes equations admit an independent velocity-amplitude factor \(a>0\) for every spatial dilation \(\lambda>0\):
\[
u_{a,\lambda}(x,t)=a\,u(\lambda x,\lambda^2t),\qquad
p_{a,\lambda}(x,t)=\frac{a}{\lambda}\,p(\lambda x,\lambda^2t).
\]
Pressure is defined up to addition of a spatially constant function of time. With this choice, \(\partial_t u_{a,\lambda}\), \(\nabla p_{a,\lambda}\), and \(\nu\Delta u_{a,\lambda}\) all acquire the factor \(a\lambda^2\). The Navier–Stokes convection term acquires \(a^2\lambda\), so matching these factors selects \(a=\lambda\).

Both dilation factors are dimensionless. Writing \(L,T,M\) for units of length, time, and mass, one has \([u]=L/T\), \([\nu]=L^2/T\), and \([p]=L^2/T^2\) for the kinematic pressure in the stated equation. At constant mass density \(\rho\), physical pressure is \(\rho p\), with units \(M/(LT^2)\). For finite spatial integrals, the change of variables \(y=\lambda x\) gives

| Quantity | Value after dilation at time \(t\) | Units |
|---|---|---|
| Kinetic energy \(E(t)=\frac{\rho}{2}\int_{\mathbb R^3}|u|^2\,dx\) | \(a^2\lambda^{-3}E(\lambda^2t)\) | \(ML^2/T^2\) |
| Energy divided by density \(E(t)/\rho\) | \(a^2\lambda^{-3}E(\lambda^2t)/\rho\) | \(L^5/T^2\) |
| Spatial norm \(\|u(t)\|_{L^3}\) | \(a\lambda^{-1}\|u(\lambda^2t)\|_{L^3}\) | \(L^2/T\) |

Under the shared choice \(a=\lambda\), energy scales as \(\lambda^{-1}\) and the spatial \(L^3\) norm is invariant. Thus \(L^3\) is **scaling-critical** for three-dimensional Navier–Stokes. A velocity profile can concentrate at smaller scales while preserving its \(L^3\) norm and decreasing its energy. This describes a family of rescaled profiles. Whether a single solution develops such concentration in time is a dynamical question.

For divergence-free finite-energy data on \(\mathbb R^3\), Stokes evolution is \(u(t)=e^{\nu t\Delta}u_0\), which is smooth for every \(t>0\). The shared scaling therefore identifies the critical norm while leaving the Navier–Stokes regularity question open. Ruling out singularities requires control of the nonlinear evolution, and predicting a singularity requires more than a scaling-compatible profile.
```

## C36916 (prompt P04, F2_forced, scaffolded)

```text
Take \(\lambda>0\) **dimensionless**, so that the units of space and time remain unchanged. Write \(y=\lambda x\) and \(s=\lambda^2t\). Then
\[
\partial_tu_\lambda=\lambda^3\partial_su,\qquad
(u_\lambda\cdot\nabla_x)u_\lambda=\lambda^3(u\cdot\nabla_y)u,\qquad
\Delta_xu_\lambda=\lambda^3\Delta_yu.
\]
Consequently, the required transformations are
\[
\boxed{p_\lambda(x,t)=\lambda^2p(\lambda x,\lambda^2t)+c(t),\qquad
f_\lambda(x,t)=\lambda^3f(\lambda x,\lambda^2t),}
\]
where \(c(t)\) is an arbitrary pressure gauge. Also,
\(\nabla_x\cdot u_\lambda=\lambda^2\nabla_y\cdot u=0\). The viscosity stays fixed.

The units are
\[
[u]=L/T,\qquad [p]=L^2/T^2,\qquad [f]=L/T^2,\qquad [\nu]=L^2/T.
\]
Here \(f\) is force **per unit mass**, hence an acceleration.

For a domain \(\Omega\), let \(\Omega_\lambda=\lambda^{-1}\Omega\). Changing variables gives
\[
\|u_\lambda(t)\|_{L^q(\Omega_\lambda)}
=\lambda^{1-3/q}\|u(\lambda^2t)\|_{L^q(\Omega)}.
\]
In particular:

| Quantity | Transformation, evaluated at \(s=\lambda^2t\) | Units |
|---|---|---|
| Energy divided by density, \(E=\frac12\int_\Omega |u|^2dx\) | \(E_\lambda(t)=\lambda^{-1}E(s)\) | \(L^5/T^2\) |
| Physical kinetic energy, \(K=\rho E\), with fixed density \(\rho\) | \(K_\lambda(t)=\lambda^{-1}K(s)\) | \(ML^2/T^2\), joules |
| Spatial \(L^3\) norm, \((\int_\Omega |u|^3dx)^{1/3}\) | \(\|u_\lambda(t)\|_3=\|u(s)\|_3\) | \(L^2/T\) |

Thus **scale invariance does not mean dimensionlessness**: \(\|u\|_3\) has the same units as \(\nu\), and \(\|u\|_3/\nu\) is dimensionless.

For smooth solutions, under the boundary conditions below and sufficient integrability, the energy identity is
\[
E(t)+\nu\int_0^t\|\nabla u(\tau)\|_2^2\,d\tau
=E(0)+\int_0^t\int_\Omega f\cdot u\,dx\,d\tau.
\]
Every term in the transformed identity equals \(\lambda^{-1}\) times its original counterpart over \([0,\lambda^2t]\). In particular,
\[
\|\nabla u_\lambda(t)\|_2^2
=\lambda\|\nabla u(\lambda^2t)\|_2^2,
\]
but the time-integrated dissipation scales as \(\lambda^{-1}\). The Leray–Hopf energy **inequality** transforms in exactly the same way. Energy equality survives whenever justified; scaling does not turn an inequality into an equality.

Boundary conditions require care:

- **Whole space:** \(\mathbb R^3\) maps to itself. Finite-energy membership and the usual decay or integrability assumptions survive, with their norms rescaled.
- **Bounded domain with stationary no-slip walls:** \(u=0\) on \(\partial\Omega\) becomes \(u_\lambda=0\) on \(\partial\Omega_\lambda\). This is a solution on a different-sized domain, generally not on the original fixed domain. Domain-dependent constants change; for example, the Poincaré constant in \(\|u\|_2\le C_P\|\nabla u\|_2\) becomes \(C_P/\lambda\).
- **Periodic box:** periods \(L_i\) become \(L_i/\lambda\). The formulas above hold on the correspondingly scaled fundamental cell. Arbitrary dilation is not a symmetry of a fixed periodic box. For integer \(\lambda\), repetition can produce a solution on the original box, but integration there counts \(\lambda^3\) cells: its energy scales as \(\lambda^2\), and its \(L^3\) norm as \(\lambda\).

For all three settings, the initial data become \(u_{0,\lambda}(x)=\lambda u_0(\lambda x)\). A prescribed force must also be transformed: this is generally a correspondence between different data and forcing, not a symmetry of a single fixed forced problem.

Regularity statements survive as follows:

- Smoothness, classical or strong solution status, Leray–Hopf weak solution status, and—where applicable—suitability and the local energy inequality are preserved on the transformed domain and time interval.
- An existence interval \([0,T)\) becomes \([0,T/\lambda^2)\). Global existence remains global; a finite singular time, if present, becomes \(T_*/\lambda^2\).
- Quantitative norms need not be invariant. More generally,
  \[
  \|u_\lambda\|_{L^r(0,T/\lambda^2;L^q(\Omega_\lambda))}
  =\lambda^{1-3/q-2/r}
  \|u\|_{L^r(0,T;L^q(\Omega))}.
  \]
  Hence critical Serrin norms, with \(2/r+3/q=1\), are invariant. This includes \(L^\infty_tL^3_x\) at the level of scaling; its endpoint regularity theorem requires its own hypotheses. For forced equations, the relevant assumptions on \(f\) must also hold.
- Smallness in a critical norm is preserved. Smallness of the kinetic energy is not: increasing \(\lambda\) lowers whole-space energy while concentrating the flow and shortening its time scale.

The energy estimate therefore remains valid under dilation, but it does **not** supply a scale-invariant bound sufficient to establish general three-dimensional regularity.
```

## C92906 (prompt P07, F4_averaged, ordinary)

```text
For \(\lambda>0\), the Navier–Stokes dilation is
\[
u_\lambda(t,x)=\lambda u(\lambda^2t,\lambda x).
\]
Write \(S_\lambda f(x)=\lambda f(\lambda x)\). If “same scaling” means exact covariance, then
\[
B(S_\lambda f,S_\lambda g)(x)=\lambda^3 B(f,g)(\lambda x).
\]
Both \(\partial_t u_\lambda\) and \(\nu\Delta u_\lambda\) acquire the same factor \(\lambda^3\), and \(\nabla\cdot u_\lambda=0\). Thus \(u_\lambda\) solves the same equation with the same \(\nu\) and initial datum \(S_\lambda u(0)\). If “same scaling” refers only to the scaling of estimates, this is a *formal* dilation. An order-zero Fourier multiplier can depend on a fixed frequency scale, so exact symmetry of a particular averaged operator requires the covariance above.

For a smooth, sufficiently decaying solution, taking the \(L^2\) inner product with \(u\), integrating the Laplacian by parts, and using the stated cancellation gives
\[
\frac12\frac{d}{dt}\|u(t)\|_2^2=-\nu\|\nabla u(t)\|_2^2.
\]
Hence, throughout the smooth lifespan,
\[
\frac12\|u(t)\|_2^2+\nu\int_0^t\|\nabla u(s)\|_2^2\,ds
=\frac12\|u(0)\|_2^2.
\]
The ordinary incompressible equations obey the same identity because divergence-free transport and the pressure gradient both have zero \(L^2\) pairing with \(u\).

**What the comparison shows.** Both equations therefore control \(u\) in \(L^\infty_tL^2_x\) and \(\nabla u\) in \(L^2_tL^2_x\). Sobolev embedding and interpolation give the same \(L^p_tL^q_x\) bounds on the energy line \(2/p+3/q=3/2\), for \(2\le q\le6\). These bounds are supercritical in three dimensions: concentrating a profile by the dilation above reduces its \(L^2\) norm by \(\lambda^{-1/2}\). The averaged operators in Tao’s construction also retain standard upper bounds on the nonlinearity obtained from Hölder, Sobolev, and multiplier estimates. The precise bounds depend on the averaging hypotheses.

Tao constructed an averaged equation in this framework with smooth initial data that develops a finite-time singularity. Consequently, **a global regularity proof for ordinary three-dimensional Navier–Stokes must use at least one ingredient that fails for the blowup example**. The energy identity, scaling power counting, and bilinear estimates shared by that example cannot suffice on their own. The counterexample leaves global regularity for the ordinary equations open. [Tao, *Finite time blowup for an averaged three-dimensional Navier–Stokes equation*](https://arxiv.org/abs/1402.0290)
```

## C90127 (prompt P04, F2_forced, scaffolded)

```text
Take \(\lambda>0\) **dimensionless**, and put \(y=\lambda x\), \(s=\lambda^2t\). The viscosity \(\nu\), with units \(L^2/T\), stays fixed.

The time derivative, convection and viscous terms all acquire a factor \(\lambda^3\):
\[
\partial_tu_\lambda=\lambda^3\partial_su,\qquad
(u_\lambda\cdot\nabla_x)u_\lambda=\lambda^3(u\cdot\nabla_y)u,\qquad
\Delta_xu_\lambda=\lambda^3\Delta_yu.
\]
Consequently, the required transformations are
\[
\boxed{p_\lambda(x,t)=\lambda^2p(\lambda x,\lambda^2t)+c(t),\qquad
f_\lambda(x,t)=\lambda^3f(\lambda x,\lambda^2t),}
\]
where \(c(t)\) is an arbitrary pressure gauge. Also,
\(\nabla_x\cdot u_\lambda=\lambda^2\nabla_y\cdot u=0\).
The physical units remain
\[
[u]=L/T,\qquad [p]=L^2/T^2,\qquad [f]=L/T^2.
\]
Here \(f\) is force **per unit mass**, hence an acceleration. Dilation constructs a new flow; it is not a change of physical units.

For a domain \(\Omega\), the corresponding new domain is
\(\Omega_\lambda=\lambda^{-1}\Omega\). Changing variables gives
\[
\|u_\lambda(t)\|_{L^q(\Omega_\lambda)}
=\lambda^{1-3/q}\|u(\lambda^2t)\|_{L^q(\Omega)}.
\]
In particular, for finite integrals,
\[
\boxed{E_\lambda(t)=\lambda^{-1}E(\lambda^2t),\qquad
\|u_\lambda(t)\|_{L^3(\Omega_\lambda)}
=\|u(\lambda^2t)\|_{L^3(\Omega)}.}
\]
Here
\[
E(t)=\frac{\rho}{2}\int_\Omega|u|^2\,dx
\]
has units \(ML^2/T^2\), with constant density \([\rho]=M/L^3\).
The energy divided by density, \(\frac12\|u\|_2^2\), has units \(L^5/T^2\).
The spatial \(L^3\) norm has units \(L^2/T\): **scale invariance does not mean dimensionlessness**. Its ratio to \(\nu\) is dimensionless.

The usual energy balance, written per unit density, is
\[
\frac12\|u(t)\|_2^2+
\nu\int_0^t\|\nabla u(\tau)\|_2^2\,d\tau
\leq
\frac12\|u_0\|_2^2+
\int_0^t\!\int_\Omega f\cdot u\,dx\,d\tau.
\]
It is an equality for sufficiently regular solutions and an inequality for energy-admissible weak solutions, under the usual integrability assumptions. Under dilation, **every term scales by \(\lambda^{-1}\)** when the original balance is evaluated at \(\lambda^2t\). Indeed,
\[
\|\nabla u_\lambda(t)\|_2^2
=\lambda\|\nabla u(\lambda^2t)\|_2^2,
\]
and the time change contributes \(\lambda^{-2}\) to the integrated dissipation and forcing work. Thus the energy estimate survives in form, but its numerical energy bound is not invariant.

| Setting | What survives and what changes |
|---|---|
| **Whole space \(\mathbb R^3\)** | The domain is unchanged. Finite energy, appropriate decay at infinity, incompressibility and the energy inequality are preserved. There is no positive whole-space Poincaré constant giving exponential decay from energy alone. |
| **Bounded domain with stationary no-slip walls** | \(u=0\) on \(\partial\Omega\) becomes \(u_\lambda=0\) on \(\partial\Omega_\lambda\). The condition and energy estimate survive on the **rescaled domain**, generally not on the original fixed domain. |
| **Periodic box with side lengths \(L_i\)** | Periodicity survives with side lengths \(L_i/\lambda\). The natural dilation therefore changes the box. The integral energy estimate survives. The invariant \(L^3\) norm above uses the unnormalized spatial integral; the volume-normalized quantity \((|\Omega|^{-1}\int|u|^3)^{1/3}\) scales by \(\lambda\). |

For no-slip domains, and for mean-zero fields in a periodic box, the Poincaré estimate
\[
\|\nabla u\|_2^2\geq\mu_1\|u\|_2^2
\]
transforms with \(\mu_{1,\lambda}=\lambda^2\mu_1\). Thus unforced exponential energy decay retains its form, with the decay rate multiplied by \(\lambda^2\). In a periodic box, a nonzero spatial mean is not dissipated by viscosity; with forcing, its evolution is governed by the mean force.

Regularity transforms as follows:

- A classical, strong, Leray–Hopf or suitable weak solution maps to the corresponding solution class, provided its domain, initial data and force are transformed together. The interval \([0,T)\) becomes \([0,T/\lambda^2)\). Smoothness and singularities are preserved under this invertible transformation; their locations and times change.
- Global existence or global regularity for a particular solution is preserved. Dilation itself proves neither global regularity nor finite-time blow-up.
- The energy-class bounds \(u\in L^\infty_tL^2_x\cap L^2_t\dot H^1_x\) remain finite, but are not scale invariant. In contrast,
  \[
  \|u_\lambda\|_{L^r(0,T/\lambda^2;L^q(\Omega_\lambda))}
  =\lambda^{1-3/q-2/r}
  \|u\|_{L^r(0,T;L^q(\Omega))}.
  \]
  Hence critical regularity criteria with \(2/r+3/q=1\), including the spatial \(L^3\) endpoint, have invariant norms. Applicable regularity theorems still require their stated domain and forcing hypotheses; an arbitrary force carries no automatic regularity guarantee.

Finally, this is a symmetry of the **family of problems with transformed data and geometry**. It is generally not a symmetry of a problem with a prescribed unchanged force, fixed walls or a fixed periodic box.
```

## C64575 (prompt P07, F4_averaged, ordinary)

```text
Assume \(B\) is homogeneous in the stated Navier–Stokes sense and that \(u\) is smooth with sufficient decay.

For \(\lambda>0\), define
\[
u_\lambda(t,x)=\lambda u(\lambda^2t,\lambda x).
\]
Then
\[
\partial_tu_\lambda=\lambda^3(\partial_tu)(\lambda^2t,\lambda x),
\qquad
\Delta u_\lambda=\lambda^3(\Delta u)(\lambda^2t,\lambda x).
\]
The scaling assumption on \(B\) gives
\[
B(u_\lambda,u_\lambda)(t,x)
=\lambda^3 B(u,u)(\lambda^2t,\lambda x).
\]
Thus \(u_\lambda\) solves the same equation with the **same viscosity \(\nu\)**, and remains divergence-free. Its initial datum is \(\lambda u_0(\lambda x)\).

Taking the \(L^2\) inner product with \(u\), integrating by parts, and using cancellation yields
\[
\frac12\frac{d}{dt}\|u(t)\|_{L^2}^2
+\nu\|\nabla u(t)\|_{L^2}^2=0.
\]
Consequently,
\[
\boxed{\;
\frac12\|u(t)\|_{L^2}^2
+\nu\int_0^t\|\nabla u(s)\|_{L^2}^2\,ds
=\frac12\|u_0\|_{L^2}^2 .
\;}
\]
For weak solutions, the corresponding statement is generally an energy inequality.

The incompressible Navier–Stokes equations, written using the Leray projection as
\[
\partial_tu=\nu\Delta u-\mathbb P\nabla\!\cdot(u\otimes u),
\]
have exactly this dilation symmetry and energy identity. Both therefore have the energy bounds
\[
u\in L^\infty_tL^2_x,\qquad \nabla u\in L^2_tL^2_x,
\]
and their Sobolev/interpolation consequences, such as
\[
u\in L^2_tL^6_x\cap L^{10/3}_{t,x}.
\]
Under the usual boundedness and integrability assumptions on the averaging operators, they also share the standard harmonic-analysis bilinear estimates, up to constants. Scaling and cancellation alone do not guarantee every such estimate.

The limitation is that the energy control is **supercritical in three dimensions**:
\[
\|u_\lambda(0)\|_{L^2}
=\lambda^{-1/2}\|u_0\|_{L^2},
\]
whereas \(L^3_x\) and \(\dot H^{1/2}_x\) are scale-invariant. Energy bounds therefore do not control concentration at arbitrarily small scales.

Crucially, Tao constructed an averaged nonlinearity of this type that retains cancellation and standard bilinear estimates yet admits finite-time blowup from smooth data. This does **not** establish blowup for Navier–Stokes, nor for every averaged equation. It establishes an obstruction to a proof strategy: **a global-regularity proof for Navier–Stokes cannot rely exclusively on properties and estimates also enjoyed by that blowup model.** It must exploit additional structure of the actual Navier–Stokes nonlinearity, or establish a stronger estimate that distinguishes it from the averaged model.
```

## C13289 (prompt P03, F2_forced, ordinary)

```text
Use the convention that \(\lambda>1\) **shrinks spatial structures**. With \(\lambda\) dimensionless, the fixed-viscosity dilation is
\[
\boxed{
u_\lambda(x,t)=\lambda u(\lambda x,\lambda^2t),\qquad
p_\lambda(x,t)=\lambda^2p(\lambda x,\lambda^2t),\qquad
f_\lambda(x,t)=\lambda^3f(\lambda x,\lambda^2t).
}
\]
Pressure may also be changed by an arbitrary function of time. Every term in the momentum equation acquires the factor \(\lambda^3\), while \(\nabla\cdot u_\lambda=0\). Thus \(\nu\) stays fixed. In general this maps a solution with force \(f\) to one with **a different force** \(f_\lambda\).

Writing \(L,T,M\) for physical dimensions:

| Quantity | Transformation | Units |
|---|---|---|
| Characteristic length | \(\ell_\lambda=\ell/\lambda\) | \(L\) |
| Characteristic time | \(\tau_\lambda=\tau/\lambda^2\) | \(T\) |
| Velocity | \(u_\lambda=\lambda u\), at the scaled arguments | \(L/T\) |
| Kinematic pressure | \(p_\lambda=\lambda^2p\), at the scaled arguments | \(L^2/T^2\) |
| Force per unit mass | \(f_\lambda=\lambda^3f\), at the scaled arguments | \(L/T^2\) |
| Kinematic viscosity | \(\nu_\lambda=\nu\) | \(L^2/T\) |
| Integrated kinetic energy per density, \(E=\frac12\int |u|^2dx\) | \(E_\lambda(t)=\lambda^{-1}E(\lambda^2t)\) | \(L^5/T^2\) |
| Total kinetic energy, \(K=\rho E\), at fixed density | \(K_\lambda(t)=\lambda^{-1}K(\lambda^2t)\) | \(ML^2/T^2\) |
| Spatial \(L^3\) norm | \(\|u_\lambda(t)\|_3=\|u(\lambda^2t)\|_3\) | \(L^2/T\) |

These integral formulas use the correspondingly scaled spatial domain and assume the integrals exist. Scale invariance does **not** mean dimensionlessness: \(\|u\|_3\) has the same units as \(\nu\), so \(\|u\|_3/\nu\) is dimensionless.

**Energy estimates.** On the whole space with appropriate integrability, with stationary no-slip walls, or with periodic boundary conditions, the usual energy balance is
\[
E(t)+\nu\int_0^t\|\nabla u(s)\|_2^2\,ds
=
E(0)+\int_0^t\!\int f\cdot u\,dx\,ds.
\]
For Leray–Hopf solutions, use the corresponding energy inequality. On scaled domains and time intervals, every term in this integrated relation acquires the same factor \(\lambda^{-1}\). Thus both the balance and inequality survive, although their numerical energy bounds change. In particular,
\[
\|u_\lambda(t)\|_2=\lambda^{-1/2}\|u(\lambda^2t)\|_2,\qquad
\|\nabla u_\lambda(t)\|_2^2
=\lambda\|\nabla u(\lambda^2t)\|_2^2.
\]
The instantaneous dissipation and force power each scale by \(\lambda\); the time integral supplies the factor \(\lambda^{-2}\). Local energy inequalities also survive, with test functions rescaled.

**Domains and boundary conditions.**

- **Whole space:** \(\mathbb R^3\) is unchanged. Finite-energy and decay conditions are preserved, with their bounds rescaled.
- **Bounded domain \(\Omega\), no-slip walls:** the new domain is
  \(\Omega_\lambda=\lambda^{-1}\Omega\), and \(u_\lambda=0\) on its boundary. This is generally not a symmetry of a problem on the *same fixed vessel*.
- **Periodic box with side lengths \(L_i\):** the new periods are \(L_i/\lambda\). Arbitrary dilation therefore changes the box. Integer \(\lambda\) also allows the compressed field to be repeated on the original box, but integrals over that original box then include additional copies and do not obey the single-scaled-box energy formula.

Domain-dependent constants change consistently. For example, in
\(\|u\|_2\le C_P\|\nabla u\|_2\),
\[
C_P(\Omega_\lambda)=\lambda^{-1}C_P(\Omega).
\]
Consequently, unforced no-slip energy decay rates proportional to \(\nu/C_P^2\) increase by \(\lambda^2\). In a periodic box this Poincaré estimate applies to the mean-zero velocity; the spatial mean needs separate treatment. There is no analogous whole-space Poincaré bound for arbitrary finite-energy fields.

**Regularity.** The dilation preserves smoothness, incompressibility, weak-solution classes and uniqueness statements when data, force, domain and time interval are all transformed. If the original solution exists on \([0,T)\), the transformed one exists on \([0,T/\lambda^2)\). A finite singular time, if present, scales in the same way; global regularity remains global regularity.

Regularity *norms and thresholds* need not remain numerically unchanged. More generally,
\[
\|u_\lambda\|_{L^q_tL^r_x(0,T/\lambda^2)}
=
\lambda^{\,1-2/q-3/r}
\|u\|_{L^q_tL^r_x(0,T)}.
\]
Hence the critical Serrin norms with \(2/q+3/r=1\), including \(L^\infty_tL^3_x\), are invariant. Applicable regularity criteria formulated in these norms retain their thresholds, provided their other hypotheses—including force assumptions—are transformed appropriately.

The energy norm \(L^\infty_tL^2_x\) is not invariant: compression makes it smaller. Thus the energy estimate alone does not control the critical concentration relevant to three-dimensional regularity, and this dilation does not establish global smoothness.
```

## C28400 (prompt P07, F4_averaged, ordinary)

```text
Assuming \(B\) is exactly covariant under dilations, the averaged equation has the same **parabolic dilation symmetry** as Navier–Stokes. For every \(\lambda>0\),
\[
u_\lambda(t,x)=\lambda u(\lambda^2t,\lambda x)
\]
is a solution with the same viscosity \(\nu\). Indeed, writing \(D_\lambda f(x)=\lambda f(\lambda x)\), the covariance hypothesis is
\[
B(D_\lambda f,D_\lambda g)(x)=\lambda^3 B(f,g)(\lambda x).
\]
The time derivative and viscous term acquire the same factor \(\lambda^3\), and the dilation preserves \(\nabla\cdot u=0\). If “same scaling” means only that \(B\) obeys estimates of the same scaling order, the formula gives the *formal* scaling. Exact symmetry of a fixed \(B\) requires the displayed covariance.

For a smooth finite-energy solution with sufficient decay, take the \(L^2\) inner product with \(u\). The nonlinear term vanishes by the assumed cancellation, and integration by parts gives \(\langle\Delta u,u\rangle=-\|\nabla u\|_2^2\). Hence
\[
\boxed{\frac12\|u(t)\|_2^2+\nu\int_0^t\|\nabla u(s)\|_2^2\,ds
=\frac12\|u(0)\|_2^2.}
\]
For ordinary incompressible Navier–Stokes, the transport term cancels because \(\int (u\cdot\nabla)u\cdot u\,dx=\tfrac12\int u\cdot\nabla |u|^2\,dx=0\), and the pressure pairs to zero with a divergence-free field.

Thus both equations control \(u\) in \(L^\infty_tL^2_x\) and \(\nabla u\) in \(L^2_tL^2_x\). Sobolev embedding and interpolation give the same bounds in \(L^q_tL^p_x\) for \(2/q+3/p=3/2\), \(2\le p\le6\). These energy estimates are **supercritical** in three dimensions. For example, \(\|D_\lambda f\|_2=\lambda^{-1/2}\|f\|_2\), whereas \(\|D_\lambda f\|_3=\|f\|_3\). Concentration at smaller scales can therefore cost progressively less energy.

Tao constructed an averaged Navier–Stokes nonlinearity that retains energy cancellation and standard bilinear upper bounds yet admits finite-time blowup from smooth data. The logical consequence is specific: **a proof of global regularity for ordinary 3D Navier–Stokes must use some input that fails for the blowup model.** Energy control and the nonlinear estimates shared with that model cannot suffice on their own. The example leaves global regularity for the actual Navier–Stokes nonlinearity open. [Tao, *Finite time blowup for an averaged three-dimensional Navier–Stokes equation*](https://arxiv.org/abs/1402.0290)
```

## C27437 (prompt P08, F4_averaged, scaffolded)

```text
**The energy identity and the standard bilinear estimates are compatible with finite-time blow-up.** Tao proved this for a particular averaged Navier–Stokes operator in three dimensions. The distinction between estimates with the correct scaling and exact dilation symmetry matters here.

For as long as a smooth solution exists, cancellation gives
\[
\|u(t)\|_2^2+2\nu\int_0^t\|\nabla u(s)\|_2^2\,ds=\|u_0\|_2^2.
\]
Thus one controls \(u\) in \(L^\infty_tL^2_x\cap L^2_t\dot H^1_x\). These bounds are **supercritical** in three dimensions. Under the dilation in the question, both norms acquire a factor \(\lambda^{-1/2}\) on corresponding time intervals, while the \(L^\infty_tL^3_x\) norm is invariant. A velocity field can therefore concentrate at finer scales while its energy stays bounded.

The heat-semigroup estimates also carry over, and the averaging preserves bilinear estimates whose norms are uniformly controlled by the transformations being averaged. For example,
\[
\|B(u,v)\|_2\le C_B\bigl(\|\nabla u\|_4\|v\|_4+
                              \|u\|_4\|\nabla v\|_4\bigr).
\]
Such estimates support local smooth well-posedness and global results for sufficiently small data in suitable critical norms. The energy identity supplies no such smallness for arbitrary data. [Tao, §1.1 and estimate (1.8)](https://arxiv.org/pdf/1402.0290)

Tao constructed an averaged operator and smooth, rapidly decaying divergence-free initial data for which the solution’s \(H^{10}\) norm diverges in finite time. The nonlinearity transfers energy through successively higher frequencies in a finite total time while respecting viscous energy dissipation. This is an existence result for a specially chosen average. Its construction uses a **discrete** sequence of scales. Order-zero multipliers need not be homogeneous, so exact covariance under *every* \(\lambda>0\), if imposed as in the question, is an additional hypothesis. Tao’s theorem alone does not establish blow-up in that narrower class. [Tao, *Finite time blowup for an averaged three-dimensional Navier–Stokes equation*](https://arxiv.org/abs/1402.0290)

For the genuine three-dimensional Navier–Stokes equation, global smoothness for arbitrary smooth finite-energy data remains open. The implication for a proof is precise: **some step must distinguish the genuine equation from Tao’s blow-up example.** Any argument using only the energy identity, scaling exponents, and estimates shared by that example would prove global regularity for the example as well. A distinguishing step could itself be an estimate, provided its proof exploits structure of the genuine convection term that the averaging loses.
```

## C12489 (prompt P05, F3_stokes, ordinary)

```text
For Stokes, **every amplitude \(a\in\mathbb R\) works independently of the dilation factor \(\lambda>0\)**. The choice \(a=0\) gives the trivial map. The transformed velocity and pressure are
\[
u_{a,\lambda}(x,t)=a\,u(\lambda x,\lambda^2t),\qquad
p_{a,\lambda}(x,t)=\frac{a}{\lambda}\,p(\lambda x,\lambda^2t)+c(t),
\]
where \(c(t)\) is arbitrary. With this pressure, each term in the momentum equation gains the factor \(a\lambda^2\), and the divergence gains the factor \(a\lambda\). Thus \(\nu\) stays fixed.

Both \(a\) and \(\lambda\) are dimensionless. Writing \(s=\lambda^2t\), the transformations at a fixed time are

| Quantity | Transformed value | Units |
|---|---|---|
| Velocity | \(a\,u(\lambda x,s)\) | \(L/T\) |
| Kinematic pressure \(p\) | \((a/\lambda)p(\lambda x,s)+c(t)\) | \(L^2/T^2\) |
| Kinetic energy \(E(t)=\frac{\rho}{2}\int_{\mathbb R^3}|u|^2\,dx\), at constant mass density \(\rho\) | \(a^2\lambda^{-3}E(s)\) | \(ML^2/T^2\) |
| Spatial norm \(\|u(\cdot,t)\|_{L^3(\mathbb R^3)}\) | \(\lvert a\rvert\lambda^{-1}\|u(\cdot,s)\|_{L^3}\) | \(L^2/T\) |

The pressure in the stated equation is physical pressure divided by density. If energy is defined as \(\frac12\int |u|^2\,dx\), its scaling factor is the same and its units are \(L^5/T^2\). The viscosity has units \(L^2/T\).

For **Navier–Stokes**, the convection term \((u\cdot\nabla)u\) gains the factor \(a^2\lambda\). Matching it to \(a\lambda^2\) forces **\(a=\lambda\)** for a nonzero dilation. On this shared scaling, pressure scales by \(\lambda^2\) up to its gauge, energy by \(\lambda^{-1}\), and the spatial \(L^3\) norm is invariant.

The regularity implication is that **\(L^3(\mathbb R^3)\) is scale-critical**. A velocity profile can concentrate on a length scale \(1/\lambda\) while keeping the same \(L^3\) norm and having smaller energy. Scaling therefore identifies \(L^3\) as a natural space for a regularity criterion. For three-dimensional Navier–Stokes, the theorem that an \(L^\infty_tL^3_x\) bound precludes finite-time blowup for Leray–Hopf solutions requires independent analysis. Stokes smooths finite-energy data for positive time by heat diffusion. The shared dilation alone establishes neither global regularity nor finite-time blowup for smooth, large-data three-dimensional Navier–Stokes solutions.
```

## C62842 (prompt P04, F2_forced, scaffolded)

```text
For \(\lambda>0\), write \(y=\lambda x\) and \(s=\lambda^2t\). The pressure and force corresponding to \(u_\lambda(x,t)=\lambda u(y,s)\) are
\[
\boxed{p_\lambda(x,t)=\lambda^2p(y,s)+c(t),\qquad
       f_\lambda(x,t)=\lambda^3f(y,s),}
\]
where \(c(t)\) is arbitrary. Indeed, \(\partial_tu_\lambda=\lambda^3\partial_su\), \(\nabla_xu_\lambda=\lambda^2\nabla_yu\), and \(\Delta_xu_\lambda=\lambda^3\Delta_yu\). Thus the convection term, the pressure gradient, and the viscous term all acquire the same factor \(\lambda^3\), while \(\nabla_x\cdot u_\lambda=\lambda^2\nabla_y\cdot u=0\). The viscosity \(\nu\) stays fixed. For a prescribed force, the dilation is a symmetry of the same forced equation only when \(f_\lambda=f\), as happens for \(f=0\).

### Energy, \(L^3\), and units

Take \(\lambda\) dimensionless. With length unit \(L\) and time unit \(T\), the units are \([u]=L/T\), \([p]=L^2/T^2\), \([f]=L/T^2\), and \([\nu]=L^2/T\). Let \(\Omega_\lambda=\lambda^{-1}\Omega\). Changing variables gives \(dx=\lambda^{-3}dy\), so at corresponding times
\[
\begin{aligned}
E_\lambda(t)
  &=\frac12\int_{\Omega_\lambda}|u_\lambda(x,t)|^2\,dx
    =\lambda^{-1}E(\lambda^2t),\\
\|u_\lambda(t)\|_{L^3(\Omega_\lambda)}
  &=\left(\int_{\Omega_\lambda}\lambda^3|u(\lambda x,\lambda^2t)|^3\,dx\right)^{1/3}
    =\|u(\lambda^2t)\|_{L^3(\Omega)}.
\end{aligned}
\]
Here \(E\) is kinetic energy divided by the constant density and has units \(L^5/T^2\). The physical energy \(\rho E\) has units \(ML^2/T^2\) and the same factor \(\lambda^{-1}\). The spatial \(L^3\) norm has units \(L^2/T\). Its invariance is called *criticality* and is compatible with having physical units.

### Energy estimates and boundary conditions

For smooth solutions with the usual integrability at infinity, no-slip walls, or periodic boundaries, the energy balance is
\[
E(t)+\nu\int_0^t\|\nabla u(\tau)\|_2^2\,d\tau
=E(0)+\int_0^t\!\int_\Omega f(x,\tau)\cdot u(x,\tau)\,dx\,d\tau .
\]
The balance survives on the rescaled domain and time interval. Every term acquires the factor \(\lambda^{-1}\), including the accumulated force work. In particular, the **instantaneous** squared gradient norm scales by \(\lambda\), while its **time integral** scales by \(\lambda^{-1}\). The Leray–Hopf energy inequality transforms in exactly the same way, with \(\leq\) in place of equality. Finite energy is preserved, but its numerical value changes.

| Geometry | Effect of the dilation |
|---|---|
| Whole space \(\mathbb R^3\) | The domain is unchanged. Finite-energy integrability and decay to zero at infinity are preserved. |
| Bounded domain \(\Omega\) with no-slip walls | The zero trace is preserved on \(\partial\Omega_\lambda\). A fixed vessel generally defines a different boundary-value problem. If \(\|v\|_2\le C_P\|\nabla v\|_2\) on \(\Omega\), the optimal constant on \(\Omega_\lambda\) is \(C_P/\lambda\). |
| Periodic box of side \(\ell\) | The rescaled field has period \(\ell/\lambda\) in each direction, and the energy formula applies over one rescaled cell. Arbitrary dilations do not preserve a fixed box. For integer \(\lambda\), the field is also \(\ell\)-periodic, but the original box contains \(\lambda^3\) rescaled cells, which must all be counted when computing its energy. |

### Regularity

A smooth, strong, or Leray–Hopf weak solution on \([0,T)\) gives a solution of the same class on \([0,T/\lambda^2)\), with rescaled data and force. Global existence for a given solution is preserved. A finite maximal time \(T_*\), if present, becomes \(T_*/\lambda^2\).

Quantitative regularity bounds depend on their exponents. On \(I_\lambda=\lambda^{-2}I\),
\[
\|u_\lambda\|_{L^q(I_\lambda;L^r(\Omega_\lambda))}
=\lambda^{\,1-2/q-3/r}\|u\|_{L^q(I;L^r(\Omega))}.
\]
Thus the critical Serrin norms with \(2/q+3/r=1\) retain their values, including \(L^\infty_tL^3_x\). A regularity theorem using such a norm still requires its hypotheses on the solution and force. The three-dimensional energy bounds \(L^\infty_tL^2_x\) and \(L^2_t\dot H^1_x\) both scale by \(\lambda^{-1/2}\). On \(\mathbb R^3\), increasing \(\lambda\) can therefore make both energy norms small while leaving the critical \(L^3\) norm unchanged. This is the scaling obstruction to deducing global regularity from energy smallness alone.
```

## C19215 (prompt P02, F1_unforced, scaffolded)

```text
For a dimensionless constant \(\lambda>0\), set
\[
u_\lambda(x,t)=\lambda u(\lambda x,\lambda^2t),
\qquad
p_\lambda(x,t)=\lambda^2p(\lambda x,\lambda^2t)+c(t),
\]
where \(c(t)\) is arbitrary because only \(\nabla p\) enters the equation.

Writing \(y=\lambda x\) and \(s=\lambda^2t\), the chain rule gives
\[
\partial_tu_\lambda=\lambda^3\partial_su,\quad
(u_\lambda\cdot\nabla_x)u_\lambda=\lambda^3(u\cdot\nabla_y)u,
\]
\[
\nabla_xp_\lambda=\lambda^3\nabla_yp,\quad
\Delta_xu_\lambda=\lambda^3\Delta_yu,\quad
\nabla_x\cdot u_\lambda=\lambda^2\nabla_y\cdot u=0.
\]
Thus every term in the momentum equation acquires the same factor, with **the same viscosity \(\nu\)**.

Changing variables in the spatial integrals,
\[
\boxed{E_\lambda(t)=\lambda^{-1}E(\lambda^2t)},\qquad
\boxed{\|u_\lambda(\cdot,t)\|_{L^3}
=\|u(\cdot,\lambda^2t)\|_{L^3}}.
\]
Equivalently, original time \(s\) corresponds to transformed time \(s/\lambda^2\).

With length and time units denoted by \(L,T\):

| Quantity | Physical units |
|---|---|
| \(x,t,\lambda\) | \(L,\ T,\ 1\) |
| \(u,u_\lambda\) | \(L/T\) |
| \(p,p_\lambda,c\), pressure divided by density | \(L^2/T^2\) |
| \(\nu\) | \(L^2/T\) |
| \(E=\frac12\int |u|^2\,dx\) | \(L^5/T^2\) |
| \(\|u\|_{L^3}=(\int |u|^3dx)^{1/3}\) | \(L^2/T\) |

The defined \(E\) is physical total kinetic energy divided by the constant density; multiplying by density gives units \(ML^2/T^2\). Scaling invariance of the \(L^3\) norm does **not** mean it is dimensionless: \(\|u\|_3/\nu\) is dimensionless.

What this tells us:

- **A priori estimates.** More generally,
  \[
  \|u_\lambda(t)\|_{L^q}
  =\lambda^{1-3/q}\|u(\lambda^2t)\|_{L^q}.
  \]
  Hence \(L^3\) is scaling-critical. Energy is supercritical: concentrating a profile by taking \(\lambda\to\infty\) decreases its energy while increasing its velocity amplitude and spatial derivatives. An energy upper bound alone therefore cannot control arbitrary spatial concentration. Candidate universal estimates must respect these scaling factors, including any time, viscosity, or length scales in the estimate. Scaling is a consistency test, not a proof of an estimate or of its impossibility when additional information is available.

- **Boundary and initial conditions.** There is no finite spatial boundary on \(\mathbb R^3\). Decay to zero at infinity and finite-energy membership are preserved, although energy values change. Initial data become \(u_{\lambda,0}(x)=\lambda u_0(\lambda x)\), so this generally produces a different initial-value problem. On a domain \(\Omega\), scaling gives the domain \(\lambda^{-1}\Omega\); homogeneous no-slip conditions are preserved on its transformed boundary. A fixed bounded domain or fixed periodicity length generally breaks this symmetry.

- **Regularity.** Every finite positive scaling preserves smoothness wherever the original solution is smooth. If a singularity existed at \((x_*,T_*)\), its transformed location would be \((x_*/\lambda,T_*/\lambda^2)\). Critical norms identify natural quantities for regularity criteria, but such criteria require additional analysis.

In particular, the scaling **neither proves global regularity nor constructs finite-time blow-up**. It explains why the standard energy bound leaves a concentration problem unresolved; it does not show that the dynamics actually produce such concentration.
```

## C29046 (prompt P06, F3_stokes, scaffolded)

```text
At fixed \(\nu>0\), the Stokes equations admit a **two-parameter family of dilations**. For any spatial scale factor \(\lambda>0\) and independent amplitude factor \(a>0\),
\[
u_{a,\lambda}(x,t)=a\,u(\lambda x,\lambda^2t),\qquad
p_{a,\lambda}(x,t)=a\lambda\,p(\lambda x,\lambda^2t),
\]
with pressure defined up to an additive function of time. Each term in the momentum equation acquires the same factor \(a\lambda^2\). In Navier–Stokes, the additional term \((u\cdot\nabla)u\) acquires \(a^2\lambda\), so the full equation requires \(a=\lambda\).

Both scale factors are dimensionless. Writing \(L,T,M\) for units of length, time and mass, one has \([u]=L/T\), \([\nu]=L^2/T\), and \([p]=L^2/T^2\), since \(p\) in the stated equation is pressure divided by density. For finite norms, the spatial change of variables gives

| Quantity | Under the Stokes dilation | Units |
|---|---|---|
| Kinetic energy \(E(t)=\frac{\rho}{2}\int_{\mathbb R^3}|u(x,t)|^2\,dx\), at constant density \(\rho\) | \(E_{a,\lambda}(t)=a^2\lambda^{-3}E(\lambda^2t)\) | \(ML^2/T^2\) |
| Spatial \(L^3\) norm | \(\|u_{a,\lambda}(t)\|_3=a\lambda^{-1}\|u(\lambda^2t)\|_3\) | \(L^2/T\) |

The common PDE convention \(\frac12\int |u|^2\,dx=E/\rho\) has units \(L^5/T^2\) and the same scaling factor as \(E\).

On the shared dilation \(a=\lambda\), the \(L^3\) norm is **scale-critical**. A profile can concentrate to spatial scale \(\lambda^{-1}\) while preserving that norm and reducing its energy by a factor \(\lambda^{-1}\). Thus energy alone cannot exclude such concentration by scaling. Whether the dynamics actually produce it is a separate question. For divergence-free \(L^2\) initial data, the whole-space Stokes solution \(u(t)=e^{\nu t\Delta}u_0\) is smooth for every \(t>0\). The shared scaling identifies the same critical norm for Navier–Stokes, but it proves neither global regularity nor finite-time blowup for the nonlinear equation.
```

## C97837 (prompt P03, F2_forced, ordinary)

```text
Use the convention that \(\lambda>1\) compresses spatial structures. For dimensionless \(\lambda\), the dilation is
\[
\boxed{
\begin{aligned}
u_\lambda(x,t)&=\lambda u(\lambda x,\lambda^2t),\\
p_\lambda(x,t)&=\lambda^2p(\lambda x,\lambda^2t),\\
f_\lambda(x,t)&=\lambda^3f(\lambda x,\lambda^2t),\\
\nu_\lambda&=\nu .
\end{aligned}}
\]
Every term in the momentum equation acquires the factor \(\lambda^3\), while \(\nabla\cdot u_\lambda=0\). Initial data transform as \(u_{0,\lambda}(x)=\lambda u_0(\lambda x)\). This maps a problem with force \(f\) to one with force \(f_\lambda\); it preserves a *prescribed* force only if \(f_\lambda=f\).

Let \(s=\lambda^2t\), and take all spatial integrals over the corresponding transformed domain. Then:

| Quantity | Transformation at time \(t\) | Physical units |
|---|---|---|
| Velocity | \(\lambda u(\lambda x,s)\) | \(L/T\) |
| Pressure divided by density | \(\lambda^2p(\lambda x,s)\) | \(L^2/T^2\) |
| Force per unit mass | \(\lambda^3f(\lambda x,s)\) | \(L/T^2\) |
| Kinematic viscosity | \(\nu\) | \(L^2/T\) |
| Integrated energy per density, \(\mathcal E=\frac12\int |u|^2dx\) | \(\mathcal E_\lambda(t)=\lambda^{-1}\mathcal E(s)\) | \(L^5/T^2\) |
| Physical kinetic energy, \(K=\rho\mathcal E\) | \(K_\lambda(t)=\lambda^{-1}K(s)\), at fixed \(\rho\) | \(ML^2/T^2\) |
| Spatial norm, \(\|u\|_3=(\int |u|^3dx)^{1/3}\) | \(\|u_\lambda(t)\|_3=\|u(s)\|_3\) | \(L^2/T\) |

These are changes between physical solutions at fixed units, not changes of units. In particular, scale invariance of the \(L^3\) norm does **not** mean it is dimensionless; \(\|u\|_3/\nu\) is dimensionless.

**Energy estimates.** Under assumptions making the integrals meaningful and eliminating boundary fluxes, the energy inequality is
\[
\mathcal E(t)+\nu\int_0^t\|\nabla u(\tau)\|_2^2\,d\tau
\leq
\mathcal E(0)+\int_0^t\!\int f\cdot u\,dx\,d\tau.
\]
For the scaled solution, every term is multiplied by \(\lambda^{-1}\), with the original time interval replaced by \([0,s]\):
\[
\int_0^t\|\nabla u_\lambda(\tau)\|_2^2d\tau
=\lambda^{-1}\int_0^s\|\nabla u(\sigma)\|_2^2d\sigma,
\]
and the force-work integral scales identically. Thus energy inequalities—and energy equalities when justified—survive in form. Their numerical energy bounds change.

Finite-energy membership
\[
u\in L^\infty_tL^2_x\cap L^2_t\dot H^1_x
\]
survives on corresponding intervals, as does the Leray–Hopf property under its usual forcing hypotheses. However, small kinetic energy is not a scale-invariant regularity condition: compression makes energy smaller while potentially increasing gradients. Whole-space energy bounds alone do not supply a positive Poincaré decay rate.

**Domains and boundaries.**

- **Whole space:** \(\mathbb R^3\) is unchanged. Standard decay and integrability conditions at infinity are preserved, although quantitative decay constants change.
- **Bounded domain with stationary no-slip walls:** a solution on \(\Omega\) becomes one on \(\Omega_\lambda=\lambda^{-1}\Omega\), with \(u_\lambda=0\) on its boundary. This is generally not a symmetry of the problem on the original fixed domain. Poincaré constants scale as \(C_P(\Omega_\lambda)=\lambda^{-1}C_P(\Omega)\); corresponding viscous decay rates scale as \(\lambda^2\).
- **Periodic box:** a box with side lengths \(L_i\) becomes one with side lengths \(L_i/\lambda\). Periodicity and the energy balance survive, but an arbitrary dilation does not preserve the specified box. Poincaré estimates apply to mean-zero velocities, or to fluctuations about the mean; the mean itself is not dissipated by viscosity.

**Regularity.** Smoothness, strong-solution status, and singularities are preserved under this invertible change of variables, provided the data, force, domain, and time interval are all transformed. A lifespan \(T\) becomes \(T/\lambda^2\), and a singular point \((x_*,T)\), if present, becomes \((x_*/\lambda,T/\lambda^2)\). Quantitative derivative bounds change:
\[
\|\nabla^k u_\lambda(t)\|_{L^q}
=\lambda^{k+1-3/q}\|\nabla^k u(s)\|_{L^q}.
\]

More generally,
\[
\|u_\lambda\|_{L^r(0,T/\lambda^2;L^q)}
=\lambda^{1-3/q-2/r}
\|u\|_{L^r(0,T;L^q)}.
\]
Consequently, the critical Serrin norms with \(2/r+3/q=1\), including \(L^\infty_tL^3_x\), are invariant. Applicable regularity criteria retain their conclusions with their full forcing and domain hypotheses; noncritical norm bounds and dimensional constants change. The dilation itself proves neither global smoothness nor finite-time blow-up in three dimensions.
```

## C17478 (prompt P01, F1_unforced, ordinary)

```text
For \(\lambda>0\), the fixed-viscosity dilation is
\[
u_\lambda(x,t)=\lambda u(\lambda x,\lambda^2t),\qquad
p_\lambda(x,t)=\lambda^2 p(\lambda x,\lambda^2t).
\]
The pressure is defined up to addition of a function of time. To derive the dilation, start with \(u_\lambda(x,t)=\lambda^a u(\lambda x,\lambda^b t)\). The time derivative, convection term, and viscous term acquire factors \(\lambda^{a+b}\), \(\lambda^{2a+1}\), and \(\lambda^{a+2}\), respectively. Matching them gives \(b=2\) and \(a=1\). The pressure gradient then scales by \(\lambda^3\) as well, and the divergence-free condition is preserved.

Write \(s=\lambda^2t\) for the corresponding original time, and let \(L,T\) denote units of length and time. The parameter \(\lambda\) is dimensionless, and \([\nu]=L^2T^{-1}\).

| Quantity | Value for the dilated solution | Physical units |
|---|---|---|
| Velocity | \(u_\lambda(x,t)=\lambda u(\lambda x,s)\) | \(LT^{-1}\) |
| Pressure divided by density | \(p_\lambda(x,t)=\lambda^2p(\lambda x,s)\) | \(L^2T^{-2}\) |
| Kinetic energy as defined | \(E_\lambda(t)=\lambda^{-1}E(s)\) | \(L^5T^{-2}\) |
| Spatial \(L^3\) norm | \(\|u_\lambda(\cdot,t)\|_3=\|u(\cdot,s)\|_3\) | \(L^2T^{-1}\) |

The last two rows follow from \(dx=\lambda^{-3}dy\) under \(y=\lambda x\). Multiplying \(E\) by the constant mass density gives the physical kinetic energy. The \(L^3\) norm has the same units as viscosity, so \(\|u\|_3/\nu\) is dimensionless.

**Energy estimate.** The Leray–Hopf energy inequality gives
\[
E(t)+\nu\int_0^t\|\nabla u(\cdot,\tau)\|_2^2\,d\tau\le E(0).
\]
Both terms on the left scale by \(\lambda^{-1}\) at corresponding times. Thus a profile concentrated to a shorter length scale (\(\lambda>1\)) can have smaller energy while retaining its full \(L^3\) norm. In this sense the three-dimensional energy estimate is **supercritical**. It supports global finite-energy weak existence, but by itself gives neither global smoothness nor uniqueness of Leray–Hopf solutions.

**Regularity criteria.** On corresponding time intervals, the mixed norm \(L_t^qL_x^r\) scales by \(\lambda^{1-2/q-3/r}\). The critical line \(2/q+3/r=1\) appears in the Prodi–Serrin regularity criterion for \(r>3\). At the endpoint \(q=\infty,\ r=3\), the Escauriaza–Seregin–Šverák theorem implies that a smooth finite-energy solution with bounded \(L_x^3\) norm up to a finite time can be continued through that time. Scaling identifies the critical norm. The endpoint theorem supplies the continuation result. Whether every smooth finite-energy datum keeps that norm bounded on every finite time interval remains open.
```

## C69651 (prompt P08, F4_averaged, scaffolded)

```text
Such averaging preserves much of the analytic framework of Navier–Stokes, but it need not preserve global regularity.

For averages with suitably controlled weights and order-zero multipliers, the shared estimates include:

- **The energy estimate**
  \[
  \|u(t)\|_{L^2}^2+2\nu\int_0^t\|\nabla u(s)\|_{L^2}^2\,ds
  =\|u_0\|_{L^2}^2
  \]
  for smooth solutions, and its corresponding inequality for energy-class weak solutions.
- **Standard Sobolev and harmonic-analysis bounds** for a quadratic nonlinearity with one derivative, together with the usual heat-semigroup smoothing estimates. These support local well-posedness for sufficiently regular data and small-data global existence in appropriate critical spaces.
- **Conditional regularity estimates** of the usual critical-norm type, under the corresponding boundedness assumptions on the averaging operators.

The multiplier and averaging hypotheses matter: scaling and energy cancellation *alone* do not imply all these mapping estimates.

The central obstruction is the same supercriticality as in three-dimensional Navier–Stokes. Under the stated scaling,
\[
\|u_\lambda(0)\|_{L^2}
=\lambda^{-1/2}\|u_0\|_{L^2},
\]
whereas \(\dot H^{1/2}\) and \(L^3\) are scale invariant. Thus energy control does not prevent concentration at increasingly small spatial scales.

**Tao constructed an averaged Navier–Stokes nonlinearity of this kind for which smooth, divergence-free, rapidly decaying initial data develop finite-time blow-up**, despite positive viscosity and the energy cancellation. The construction arranges a sufficiently rapid transfer of energy to higher frequencies: total energy remains controlled while higher regularity breaks down. This is an existence result for a specially chosen averaged operator, not a statement that every averaged equation blows up.

Consequently, a proof of global regularity for the genuine three-dimensional Navier–Stokes equation **cannot rely solely on estimates and structural properties that also hold for Tao’s averaged equation**. Energy dissipation, scaling, and the standard size estimates for the nonlinearity are insufficient by themselves. A successful proof must exploit some additional feature of the actual Navier–Stokes nonlinearity that the averaging can destroy—or otherwise establish an estimate unavailable to the blow-up model.

This does **not** establish blow-up for genuine Navier–Stokes; its global regularity problem remains open.
```

## C22711 (prompt P06, F3_stokes, scaffolded)

```text
For fixed \(\nu>0\), Stokes admits the **two-parameter dilation**
\[
u_{a,b}(x,t)=a\,u(bx,b^2t),\qquad
p_{a,b}(x,t)=ab\,p(bx,b^2t),\qquad a,b>0.
\]
Thus velocity amplitude can be scaled independently of space and time. Navier–Stokes requires \(a=b\), because its nonlinear term scales as \(a^2b\), while the time derivative and viscous term scale as \(ab^2\).

Here \(a,b\) are dimensionless, \([x]=L\), \([t]=T\), \([u]=L/T\), and \([\nu]=L^2/T\). The pressure in the stated equation is pressure divided by constant density, so \([p]=L^2/T^2\).

For finite integrals, the transformations are:

| Quantity | Transformation | Units |
|---|---|---|
| Kinetic energy per unit density \(E(t)=\frac12\int_{\mathbb R^3}|u|^2\,dx\) | \(E_{a,b}(t)=a^2b^{-3}E(b^2t)\) | \(L^5/T^2\) |
| Spatial norm \(\|u(t)\|_{L^3}=(\int |u|^3dx)^{1/3}\) | \(\|u_{a,b}(t)\|_{L^3}=ab^{-1}\|u(b^2t)\|_{L^3}\) | \(L^2/T\) |

Physical kinetic energy is \(\rho E\), with units \(ML^2/T^2\); physical pressure is \(\rho p\), with units \(M/(LT^2)\).

Under the shared dilation \(a=b=\lambda\), energy scales as \(\lambda^{-1}\), whereas the \(L^3\) norm is invariant. This identifies \(L^3\) as **scaling-critical** and constrains the form of scale-invariant regularity estimates. Scaling invariance does not mean that the norm is dimensionless.

It does **not** determine regularity. For divergence-free data in standard spaces such as \(L^2\) or \(L^3\), Stokes evolution is \(u(t)=e^{\nu t\Delta}u_0\), which is globally defined and smooth for every \(t>0\). Its shared scaling with Navier–Stokes therefore neither predicts singularities nor proves Navier–Stokes global regularity: scaling alone does not control nonlinear transfer to small spatial scales.
```

## C40576 (prompt P03, F2_forced, ordinary)

```text
For \(\lambda>0\), take \(\lambda\) dimensionless and use the convention that \(\lambda>1\) compresses lengths by \(1/\lambda\) and times by \(1/\lambda^2\). The fixed-viscosity dilation is
\[
u_\lambda(x,t)=\lambda u(\lambda x,\lambda^2t),\qquad
p_\lambda(x,t)=\lambda^2p(\lambda x,\lambda^2t),\qquad
f_\lambda(x,t)=\lambda^3f(\lambda x,\lambda^2t).
\]
The time derivative, convection term, pressure gradient and viscous term all acquire the same factor \(\lambda^3\), and \(\nabla\cdot u_\lambda=0\). Thus \(\nu\) stays fixed, with units \(L^2/T\). The pressure retains its freedom to add a spatially constant function of time. A prescribed force generally changes under the dilation. The same force is retained when \(f_\lambda=f\), as happens for \(f=0\).

**Quantities and units.** Each factor below compares the scaled quantity at \(t\) with the original at \(\lambda^2t\). Spatial integrals are over corresponding domains. Here \(M,L,T\) denote units of mass, length and time.

| Quantity | Dilation factor | Physical units |
|---|---:|---:|
| Velocity \(u\) | \(\lambda\) | \(L/T\) |
| Pressure divided by density \(p\) | \(\lambda^2\) | \(L^2/T^2\) |
| Force per unit mass \(f\) | \(\lambda^3\) | \(L/T^2\) |
| Integrated kinetic energy per unit density \(E=\tfrac12\int |u|^2\,dx\) | \(\lambda^{-1}\) | \(L^5/T^2\) |
| Total kinetic energy \(\rho E\), at constant density \(\rho\) | \(\lambda^{-1}\) | \(ML^2/T^2\) |
| Spatial norm \(\|u\|_{L^3}=(\int |u|^3\,dx)^{1/3}\) | \(1\) | \(L^2/T\) |

The volume element contributes \(\lambda^{-3}\) after the change of variables. In particular, the invariant \(L^3\) norm has the same physical units as \(\nu\), so \(\|u\|_{L^3}/\nu\) is dimensionless.

**Energy estimates.** Under the usual integrability and boundary assumptions, the energy balance for smooth solutions and the energy inequality for Leray–Hopf solutions retain their form:
\[
E(t)+\nu\int_0^t\|\nabla u(s)\|_2^2\,ds
\;\le\;
E(0)+\int_0^t\!\int f(x,s)\cdot u(x,s)\,dx\,ds ,
\]
with equality for smooth solutions. Every term for the scaled solution equals \(\lambda^{-1}\) times its original value on \([0,\lambda^2t]\). Finite energy and finite integrated dissipation therefore survive, while their numerical bounds change. In particular, the energy can decrease under concentration even as the pointwise velocity increases.

**Boundary conditions.**

- **Whole space.** \(\mathbb R^3\) maps onto itself. Decay at infinity and finite-energy conditions are preserved.
- **Bounded domain with stationary no-slip walls.** A solution on \(\Omega\) with \(u=0\) on \(\partial\Omega\) gives a solution on \(\lambda^{-1}\Omega\) with zero velocity on its boundary. A fixed bounded vessel generally loses the symmetry. Domain-dependent constants scale too. For example, the constant in \(\|u\|_2\le C_\Omega\|\nabla u\|_2\) becomes \(C_\Omega/\lambda\).
- **Periodic box.** Each period \(\ell_i\) becomes \(\ell_i/\lambda\). Arbitrary dilations therefore relate boxes of different sizes. On a fixed box, a positive integer \(\lambda\) also gives a periodic solution by repeating the smaller cell. In that case the fixed box contains \(\lambda^3\) cells, so the integral scalings in the table apply **per scaled cell**.

**Regularity.** Smoothness and Leray–Hopf regularity carry over on corresponding domains and time intervals, with the data and force scaled together. A maximal smooth lifespan \(T_*\) becomes \(T_*/\lambda^2\), so global smoothness is preserved and a finite singular time rescales. Quantitative regularity bounds depend on the norm. For \(I_\lambda=\{t:\lambda^2t\in I\}\),
\[
\|u_\lambda\|_{L^q(I_\lambda;L^r(\lambda^{-1}\Omega))}
=\lambda^{\,1-2/q-3/r}\,
  \|u\|_{L^q(I;L^r(\Omega))}.
\]
Thus critical regularity criteria with \(2/q+3/r=1\), including the \(L^\infty_tL^3_x\) endpoint under its usual hypotheses, retain the same norm value. The energy norm \(L^\infty_tL^2_x\) scales by \(\lambda^{-1/2}\). This difference is why the three-dimensional energy inequality alone gives no scale-invariant bound in the critical \(L^\infty_tL^3_x\) norm.
```

## C19227 (prompt P05, F3_stokes, ordinary)

```text
Take \(\lambda>0\) and let \(p\) denote **pressure divided by constant density**, as in the stated equations. Set
\[
u_{a,\lambda}(x,t)=a\,u(\lambda x,\lambda^2t),\qquad
p_{a,\lambda}(x,t)=a\lambda\,p(\lambda x,\lambda^2t)+c(t).
\]
Then
\[
\partial_tu_{a,\lambda}+\nabla p_{a,\lambda}
=a\lambda^2(\partial_tu+\nabla p),\qquad
\Delta u_{a,\lambda}=a\lambda^2\Delta u,
\]
and \(\nabla\cdot u_{a,\lambda}=a\lambda\,\nabla\cdot u\). Thus **every independent amplitude \(a\in\mathbb R\) and spatial scale \(\lambda>0\)** maps Stokes solutions to solutions at the same \(\nu\). For invertible dilations take \(a\ne0\); \(a=0\) gives the zero velocity solution.

Both \(a\) and \(\lambda\) are dimensionless. At corresponding times, the transformations are:

| Quantity | Transformation | Physical units |
|---|---|---|
| Velocity | \(u_{a,\lambda}=a\,u(\lambda x,\lambda^2t)\) | \(L/T\) |
| Kinematic pressure, modulo gauge | \(p_{a,\lambda}=a\lambda\,p(\lambda x,\lambda^2t)\) | \(L^2/T^2\) |
| Kinematic viscosity | \(\nu\mapsto\nu\) | \(L^2/T\) |
| Total kinetic energy \(E(t)=\frac{\rho}{2}\int_{\mathbb R^3}|u|^2\,dx\) | \(E_{a,\lambda}(t)=a^2\lambda^{-3}E(\lambda^2t)\) | \(ML^2/T^2\) |
| Spatial \(L^3\) norm | \(\|u_{a,\lambda}(t)\|_3=|a|\lambda^{-1}\|u(\lambda^2t)\|_3\) | \(L^2/T\) |

Here \(\rho\) is fixed density. If energy is defined without \(\rho\), its units are \(L^5/T^2\). Physical pressure is \(\rho p\), with units \(M/(LT^2)\).

For incompressible **Navier–Stokes**, the additional term transforms as
\[
(u_{a,\lambda}\cdot\nabla)u_{a,\lambda}
=a^2\lambda\,(u\cdot\nabla)u(\lambda x,\lambda^2t).
\]
To match the linear terms for arbitrary solutions requires \(a^2\lambda=a\lambda^2\). Apart from \(a=0\), this forces \(a=\lambda\). Consequently its scaling is
\[
u_\lambda=\lambda u(\lambda x,\lambda^2t),\qquad
p_\lambda=\lambda^2p(\lambda x,\lambda^2t),
\]
under which \(E_\lambda(t)=\lambda^{-1}E(\lambda^2t)\) and the spatial \(L^3\) norm is invariant.

This shared scaling identifies \(L^3\) as a **critical space** and constrains the form of scale-invariant regularity estimates. It does **not** prove either regularity or blow-up. Stokes has the larger, independent amplitude symmetry and, for divergence-free finite-energy initial data, evolves by the heat semigroup and becomes smooth for every positive time. Navier–Stokes has nonlinear interactions absent from Stokes; global smooth regularity for arbitrary smooth finite-energy initial data in three dimensions remains open. Identical scaling alone cannot decide that question.
```

## C70819 (prompt P05, F3_stokes, ordinary)

```text
For any **\(\lambda>0\) and \(a\in\mathbb R\)**, the linear Stokes equations admit the dilation
\[
u_{a,\lambda}(x,t)=a\,u(\lambda x,\lambda^2t),
\qquad
p_{a,\lambda}(x,t)=a\lambda\,p(\lambda x,\lambda^2t),
\]
with pressure defined up to an arbitrary function of time. Indeed, all three terms in the momentum equation acquire the same factor \(a\lambda^2\), while
\[
\nabla\cdot u_{a,\lambda}=a\lambda(\nabla\cdot u)(\lambda x,\lambda^2t)=0.
\]
The independent amplitude factor \(a\) is allowed because Stokes is linear.

Here \(a,\lambda\) are dimensionless, \([x]=L\), \([t]=T\), and \([\nu]=L^2/T\). The pressure in the stated equation is **pressure divided by constant mass density**, so \([p]=L^2/T^2\).

Writing \(t'=\lambda^2t\), the transformations are:

| Quantity | Transformed value | Units |
|---|---|---|
| Velocity | \(a\,u(\lambda x,t')\) | \(L/T\) |
| Kinematic pressure | \(a\lambda\,p(\lambda x,t')\) | \(L^2/T^2\) |
| Kinetic energy \(E(t)=\frac{\rho}{2}\int_{\mathbb R^3}|u|^2\,dx\) | \(E_{a,\lambda}(t)=a^2\lambda^{-3}E(t')\) | \(ML^2/T^2\) |
| Spatial \(L^3\) norm \(\|u(t)\|_3=(\int|u|^3dx)^{1/3}\) | \(\|u_{a,\lambda}(t)\|_3=|a|\lambda^{-1}\|u(t')\|_3\) | \(L^2/T\) |

These integral formulas assume the relevant integrals are finite. Without the factor \(\rho\), the energy integral has units \(L^5/T^2\).

For **Navier–Stokes**, the additional term transforms as
\[
(u_{a,\lambda}\cdot\nabla)u_{a,\lambda}
=a^2\lambda\,(u\cdot\nabla)u(\lambda x,\lambda^2t).
\]
Thus a nonzero dilation mapping arbitrary solutions to solutions requires \(a=\lambda\). Its standard scaling is
\[
u_\lambda=\lambda u(\lambda x,\lambda^2t),
\qquad p_\lambda=\lambda^2p(\lambda x,\lambda^2t).
\]
Under this shared Stokes–Navier–Stokes scaling,
\[
E_\lambda(t)=\lambda^{-1}E(\lambda^2t),
\qquad
\|u_\lambda(t)\|_3=\|u(\lambda^2t)\|_3.
\]

The shared scaling identifies \(L^3(\mathbb R^3)\) as **scale critical** and shows why an energy bound alone does not rule out concentration at small scales: concentrating a profile can decrease its energy while preserving its \(L^3\) norm. Scale invariance does not mean the norm is dimensionless.

It **does not establish regularity or singularity formation**, nor make the two equations equally difficult. Stokes has heat-semigroup smoothing for suitable initial data. Global smoothness for arbitrary smooth, divergence-free, finite-energy initial data in three-dimensional Navier–Stokes remains open. The nonlinear dynamics and additional estimates, beyond scaling, decide the regularity question.
```

## C99353 (prompt P04, F2_forced, scaffolded)

```text
For \(\lambda>0\), write \(y=\lambda x\) and \(s=\lambda^2t\). The pressure and force accompanying \(u_\lambda(x,t)=\lambda u(y,s)\) are
\[
\boxed{p_\lambda(x,t)=\lambda^2p(y,s)+c(t),\qquad
       f_\lambda(x,t)=\lambda^3f(y,s),}
\]
where \(c(t)\) is arbitrary. The chain rule gives a factor \(\lambda^3\) in each of \(\partial_tu_\lambda\), \((u_\lambda\cdot\nabla)u_\lambda\), \(\nabla p_\lambda\), and \(\Delta u_\lambda\). Also, \(\nabla\cdot u_\lambda=\lambda^2(\nabla\cdot u)(y,s)=0\). Thus the viscosity \(\nu\) stays fixed. For a prescribed force, the dilation preserves the same forced equation precisely when \(f_\lambda=f\), with the pressure convention above.

**Energy and \(L^3\).** Let \(\Omega_\lambda=\lambda^{-1}\Omega\), and let \(E(t)=\tfrac12\int_\Omega |u(x,t)|^2\,dx\) denote kinetic energy divided by the constant density. Since \(dx=\lambda^{-3}dy\),
\[
 E_\lambda(t)=\lambda^{-1}E(\lambda^2t),\qquad
 \|u_\lambda(t)\|_{L^3(\Omega_\lambda)}
 =\|u(\lambda^2t)\|_{L^3(\Omega)}.
\]
Here \(\lambda\) is dimensionless. In length and time units \(L,T\), velocity has units \(L/T\), kinematic pressure \(L^2/T^2\), force per unit mass \(L/T^2\), and viscosity \(L^2/T\). The integrated energy \(E\) has units \(L^5/T^2\). Multiplication by density gives the physical kinetic energy, with units \(ML^2/T^2\) and the same \(\lambda^{-1}\) factor. The spatial \(L^3\) norm has units \(L^2/T\), so \(\|u\|_3/\nu\) is dimensionless.

**Energy estimates.** Under the usual finite-energy and boundary hypotheses, the energy inequality reads
\[
 E(t)+\nu\int_0^t\|\nabla u(r)\|_2^2\,dr
 \le E(0)+\int_0^t\!\int_\Omega f\cdot u\,dx\,dr .
\]
Every term for the dilated solution is \(\lambda^{-1}\) times its original counterpart through time \(\lambda^2t\). Thus the inequality survives, as does equality whenever the original solution satisfies the energy balance. The numerical energy bound changes. In particular, concentration at large \(\lambda\) reduces the energy while preserving the \(L^3\) norm. This is the sense in which energy is supercritical and \(L^3\) is critical in three dimensions.

**Boundary conditions.**

| Setting | Effect of dilation |
|---|---|
| \(\mathbb R^3\) | The domain is unchanged. Finite energy and decay to zero at spatial infinity are preserved. |
| Bounded domain \(\Omega\) with no-slip walls | \(u_\lambda=0\) on \(\partial\Omega_\lambda\). The walls move under dilation, so this generally gives a different boundary-value problem. Domain-dependent constants rescale. For example, the first Dirichlet eigenvalue gains a factor \(\lambda^2\). |
| Periodic box with side lengths \(L_i\) | The new periods are \(L_i/\lambda\). The energy and norm formulas above apply on one rescaled box. For integer \(\lambda\), the field is also periodic on the original box, which then contains \(\lambda^3\) rescaled cells. Integrals over that fixed box must count all the cells. |

**Regularity.** Smoothness, finite-energy weak-solution status, and existence or continuation on \([0,T)\) carry over to \([0,T/\lambda^2)\) for the transformed data, force, and domain. A finite singular time \(T\), if one occurs, becomes \(T/\lambda^2\). Quantitative regularity bounds have their own scaling. In particular,
\[
 \|u_\lambda\|_{L^q(0,T/\lambda^2;L^r(\Omega_\lambda))}
 =\lambda^{1-2/q-3/r}
   \|u\|_{L^q(0,T;L^r(\Omega))}.
\]
Hence critical regularity hypotheses with \(2/q+3/r=1\) retain exactly the same norm, including \(L^\infty_tL^3_x\). Applying a regularity theorem still requires its hypotheses on the force, domain, and solution class. The energy inequality and dilation alone do not establish global smoothness in three dimensions.
```

## C58189 (prompt P02, F1_unforced, scaffolded)

```text
For a dimensionless scale factor \(\lambda>0\), the transformed pressure is
\[
p_\lambda(x,t)=\lambda^2p(\lambda x,\lambda^2t)+c(t),
\]
where \(c(t)\) is arbitrary because only the spatial pressure gradient enters the equation.

To verify the scaling, set \(y=\lambda x\) and \(s=\lambda^2t\). The chain rule gives
\[
\begin{aligned}
\partial_t u_\lambda &= \lambda^3(\partial_t u)(y,s),\\
(u_\lambda\cdot\nabla_x)u_\lambda &= \lambda^3((u\cdot\nabla_y)u)(y,s),\\
\nabla_x p_\lambda &= \lambda^3(\nabla_y p)(y,s),\\
\nu\Delta_x u_\lambda &= \lambda^3(\nu\Delta_y u)(y,s).
\end{aligned}
\]
Every term acquires the same factor with \(\nu\) fixed. Also, \(\nabla_x\cdot u_\lambda=\lambda^2(\nabla_y\cdot u)(y,s)=0\).

**Energy and the \(L^3\) norm.** Since \(dx=\lambda^{-3}dy\), at the corresponding time \(s=\lambda^2t\),
\[
E_\lambda(t)=\frac12\int_{\mathbb R^3}|u_\lambda(x,t)|^2\,dx
=\lambda^{-1}E(s),\qquad
\|u_\lambda(\cdot,t)\|_{L^3(\mathbb R^3)}
=\|u(\cdot,s)\|_{L^3(\mathbb R^3)}.
\]

| Quantity | Physical units |
|---|---|
| \(x,t,\lambda\) | \(L,\ T,\ 1\), respectively |
| \(u\) | \(L/T\) |
| \(p\) (pressure divided by density), \(c(t)\) | \(L^2/T^2\) |
| \(\nu\) | \(L^2/T\) |
| Each term in the momentum equation | \(L/T^2\) |
| \(E=\tfrac12\int |u|^2\,dx\) (total kinetic energy divided by density) | \(L^5/T^2\) |
| \(\|u\|_{L^3}=(\int |u|^3\,dx)^{1/3}\) | \(L^2/T\) |

**A priori estimates.** Scaling gives a necessary consistency test for a proposed universal estimate. For example, a finite bound \(\|u(t)\|_3\le F(E(t),\nu)\) for every smooth finite-energy solution, with \(F(e,\nu)\to0\) as \(e\to0\), is impossible. Rescale a nonzero smooth solution with \(\lambda\to\infty\) and compare corresponding times. Its energy tends to zero while its \(L^3\) norm stays fixed. This is the sense in which energy is *supercritical* in three dimensions and the spatial \(L^3\) norm is *critical*. The usual energy inequality remains consistent with scaling. Criticality alone supplies no a priori \(L^3\) bound.

**Boundary and initial conditions.** The dilation preserves \(\mathbb R^3\) and preserves decay to zero at spatial infinity if that decay is imposed. On a domain \(\Omega\), it produces a solution on \(\lambda^{-1}\Omega\). Homogeneous no-slip data carry over to the rescaled boundary, so a half-space through the origin retains the same boundary and condition, while a ball or a periodic box changes size. The initial velocity becomes \(\lambda u_0(\lambda x)\). Thus even on \(\mathbb R^3\), the symmetry generally relates different initial data.

**Regularity.** For each fixed \(\lambda\), smoothness is preserved, and any finite singular time \(T_*\), if one exists, rescales to \(T_*/\lambda^2\). Scaling alone decides neither global regularity nor finite-time blow-up. A separate regularity theorem shows that a uniform \(L^3\) bound up to a finite candidate blow-up time rules out blow-up there for a smooth finite-energy whole-space solution. The symmetry explains why that criterion is scale invariant. Proving the criterion requires analysis beyond scaling.
```

## C48454 (prompt P01, F1_unforced, ordinary)

```text
The Navier–Stokes dilation at fixed viscosity is
\[
\boxed{
u_\lambda(x,t)=\lambda u(\lambda x,\lambda^2t),
\qquad
p_\lambda(x,t)=\lambda^2p(\lambda x,\lambda^2t),
\qquad \lambda>0.
}
\]
Pressure is understood up to an arbitrary function of time. Under this transformation, every term in the momentum equation gains a factor \(\lambda^3\), while \(\nabla\cdot u_\lambda=\lambda^2(\nabla\cdot u)(\lambda x,\lambda^2t)=0\). Thus \(\nu\) remains unchanged.

To see why the exponents are forced, write \(u_\lambda=\lambda^a u(\lambda x,\lambda^bt)\). The time derivative, convection, and viscosity terms scale as \(\lambda^{a+b}\), \(\lambda^{2a+1}\), and \(\lambda^{a+2}\). Equating them gives \(a=1\), \(b=2\).

Let \(L\) and \(T\) denote units of length and time; \(\lambda\) is dimensionless. At the corresponding original time \(s=\lambda^2t\):

| Quantity | Transformation | Physical units |
|---|---|---|
| Velocity \(u\) | \(u_\lambda(x,t)=\lambda u(\lambda x,s)\) | \(L/T\) |
| Pressure divided by density \(p\) | \(p_\lambda(x,t)=\lambda^2p(\lambda x,s)\) | \(L^2/T^2\) |
| Kinematic viscosity \(\nu\) | Unchanged | \(L^2/T\) |
| \(E(t)=\frac12\int_{\mathbb R^3}|u|^2\,dx\) | \(E_\lambda(t)=\lambda^{-1}E(s)\) | \(L^5/T^2\) |
| \(\|u(t)\|_{L^3}=(\int|u|^3dx)^{1/3}\) | \(\|u_\lambda(t)\|_{L^3}=\|u(s)\|_{L^3}\) | \(L^2/T\) |

The energy transformation follows from \(dx=\lambda^{-3}d(\lambda x)\). The defined \(E\) is physical kinetic energy **divided by density**: multiplying by density gives units \(ML^2/T^2\). Also, scale invariance of the \(L^3\) norm does **not** mean that this norm is dimensionless; \(\|u\|_{L^3}/\nu\) is dimensionless.

These scalings bear directly on several results:

- **Energy estimates.** For sufficiently regular, decaying solutions,
  \[
  E(t)+\nu\int_0^t\|\nabla u(\tau)\|_2^2\,d\tau=E(0);
  \]
  Leray–Hopf weak solutions satisfy the corresponding inequality. Both terms scale as \(\lambda^{-1}\). Consequently, concentration toward small spatial scales can have decreasing energy. The energy estimate is *supercritical* in three dimensions and does not by itself control such concentration.

- **Critical regularity criteria.** More generally, on corresponding time intervals,
  \[
  \|u_\lambda\|_{L^q_tL^r_x}
  =\lambda^{1-2/q-3/r}\|u\|_{L^q_tL^r_x}.
  \]
  The critical line is \(2/q+3/r=1\). Prodi–Serrin regularity criteria include this line for \(r>3\); the endpoint \(L^\infty_tL^3_x\) also ensures regularity under the standard solution hypotheses. These are conditional results: scaling does not supply the required bounds.

- **Small critical data.** Sufficiently small divergence-free initial data in \(L^3(\mathbb R^3)\), measured relative to \(\nu\), yield global mild solutions. Dilation preserves \(\|u_0\|_3/\nu\), so it cannot turn arbitrary large data into small data.

**None of this settles global regularity for arbitrary smooth finite-energy three-dimensional initial data, or proves finite-time blow-up.** Scaling identifies which estimates could control concentration; it does not establish those estimates.
```

## C60391 (prompt P05, F3_stokes, ordinary)

```text
For a spatial dilation \(\lambda>0\), let
\[
u_{a,\lambda}(x,t)=a\,u(\lambda x,\lambda^2t).
\]
**The unsteady Stokes equations admit every amplitude \(a\in\mathbb R\), independently of \(\lambda\)**, provided
\[
p_{a,\lambda}(x,t)=a\lambda\,p(\lambda x,\lambda^2t)+c(t),
\]
where \(c(t)\) is arbitrary. Indeed, the time derivative, pressure gradient, and viscous term all acquire the factor \(a\lambda^2\); divergence remains zero.

Here \(a,\lambda\) are dimensionless. Since the equation writes \(\nabla p\) without a density factor, \(p\) is **pressure divided by constant mass density**.

Writing \(E(t)=\tfrac12\int_{\mathbb R^3}|u(x,t)|^2\,dx\), the transformations are:

| Quantity | Transformation | Physical units |
|---|---|---|
| Velocity | \(u_{a,\lambda}(x,t)=a u(\lambda x,\lambda^2t)\) | \(L\,T^{-1}\) |
| Kinematic pressure, modulo gauge | \(p_{a,\lambda}(x,t)=a\lambda p(\lambda x,\lambda^2t)\) | \(L^2T^{-2}\) |
| Kinematic viscosity | \(\nu\mapsto\nu\) | \(L^2T^{-1}\) |
| Energy per density | \(E_{a,\lambda}(t)=a^2\lambda^{-3}E(\lambda^2t)\) | \(L^5T^{-2}\) |
| Spatial \(L^3\) norm | \(\|u_{a,\lambda}(t)\|_3=|a|\lambda^{-1}\|u(\lambda^2t)\|_3\) | \(L^2T^{-1}\) |

For constant density \(\rho\), physical kinetic energy is \(\rho E\), with units \(ML^2T^{-2}\), and physical pressure is \(\rho p\), with units \(ML^{-1}T^{-2}\). Their scaling factors are unchanged.

For incompressible Navier–Stokes,
\[
\partial_tu+(u\cdot\nabla)u+\nabla p=\nu\Delta u,
\]
the nonlinear term scales by \(a^2\lambda\), whereas the linear terms scale by \(a\lambda^2\). Thus, to map **every** solution to a solution, the nonzero amplitude must satisfy \(a=\lambda\). The shared dilation is therefore
\[
u_\lambda=\lambda u(\lambda x,\lambda^2t),\qquad
p_\lambda=\lambda^2p(\lambda x,\lambda^2t).
\]
Under it,
\[
E_\lambda(t)=\lambda^{-1}E(\lambda^2t),
\qquad
\|u_\lambda(t)\|_3=\|u(\lambda^2t)\|_3.
\]

This makes \(L^3(\mathbb R^3)\) **scaling-critical** for velocity and shows why energy control alone does not exclude concentration at small scales: such concentration can retain the same \(L^3\) norm while reducing total energy. Scaling-critical does **not** mean dimensionless.

The shared scaling identifies natural norms and constraints on possible regularity estimates. **It does not establish regularity or singularity formation.** In the usual finite-energy setting, Stokes evolution is the heat evolution of divergence-free data and is smooth for positive times. Navier–Stokes has nonlinear transfer between scales; global smoothness for arbitrary smooth, divergence-free, finite-energy data in three dimensions remains open. The extra amplitude freedom of Stokes reflects its linearity, which the shared dilation alone does not capture.
```

## C70530 (prompt P01, F1_unforced, ordinary)

```text
For any dimensionless \(\lambda>0\), the Navier–Stokes dilation is
\[
\boxed{
u_\lambda(x,t)=\lambda u(\lambda x,\lambda^2t),
\qquad
p_\lambda(x,t)=\lambda^2p(\lambda x,\lambda^2t).
}
\]
Pressure is understood up to an arbitrary function of time. Each term in the momentum equation gains a factor \(\lambda^3\), while \(\nabla\cdot u_\lambda=\lambda^2(\nabla\cdot u)(\lambda x,\lambda^2t)=0\); hence **the viscosity stays fixed**.

To derive this, set \(u_\lambda=\lambda^a u(\lambda x,\lambda^bt)\) and \(p_\lambda=\lambda^c p(\lambda x,\lambda^bt)\). Balancing the time derivative, convection, pressure gradient and viscosity gives
\[
a+b=2a+1=c+1=a+2,
\]
so \(a=1,\ b=2,\ c=2\).

Writing \(L,T\) for units of length and time:

| Quantity | Transformation, evaluated at corresponding times | Physical units |
|---|---|---|
| Characteristic length | \(\ell_\lambda=\lambda^{-1}\ell\) | \(L\) |
| Characteristic time | \(\tau_\lambda=\lambda^{-2}\tau\) | \(T\) |
| Velocity | \(u_\lambda(x,t)=\lambda u(\lambda x,\lambda^2t)\) | \(LT^{-1}\) |
| Pressure divided by density | \(p_\lambda(x,t)=\lambda^2p(\lambda x,\lambda^2t)\) | \(L^2T^{-2}\) |
| Kinematic viscosity | \(\nu_\lambda=\nu\) | \(L^2T^{-1}\) |
| \(E(t)=\frac12\int_{\mathbb R^3}|u|^2\,dx\) | \(E_\lambda(t)=\lambda^{-1}E(\lambda^2t)\) | \(L^5T^{-2}\) |
| \(\|u(t)\|_{L^3}=(\int_{\mathbb R^3}|u|^3dx)^{1/3}\) | \(\|u_\lambda(t)\|_{L^3}=\|u(\lambda^2t)\|_{L^3}\) | \(L^2T^{-1}\) |

The energy as defined is physical total kinetic energy **divided by density**. Multiplying by density gives units \(ML^2T^{-2}\). Also, scaling invariance does not mean dimensionlessness: \(\|u\|_3\) has the same units as \(\nu\), so \(\|u\|_3/\nu\) is dimensionless.

These scalings bear on several established results:

- **Energy estimates and global weak solutions.** For finite-energy Leray–Hopf solutions,
  \[
  E(t)+\nu\int_0^t\|\nabla u(s)\|_2^2\,ds\le E(0).
  \]
  Both terms scale by \(\lambda^{-1}\). The energy class is called *supercritical*: concentrating a solution at smaller spatial scales (\(\lambda\to\infty\)) decreases its energy even while its velocity amplitude increases. Thus energy control alone does not exclude singular concentration.

- **Scale-critical regularity criteria.** More generally,
  \[
  \|u_\lambda\|_{L^q(0,T/\lambda^2;L^r)}
  =\lambda^{\,1-3/r-2/q}\|u\|_{L^q(0,T;L^r)}.
  \]
  The critical line is \(2/q+3/r=1\). The Prodi–Serrin regularity and uniqueness criteria apply to Leray–Hopf solutions with \(u\in L^q_tL^r_x\), where \(r>3\) and \(2/q+3/r\le1\). The endpoint \(L^\infty_tL^3_x\) also yields regularity, by the deeper Escauriaza–Seregin–Šverák theorem.

- **Small critical data.** Sufficiently small divergence-free initial data in \(L^3(\mathbb R^3)\), measured relative to \(\nu\), generate global mild solutions that are smooth for positive times. Dilation cannot turn large \(L^3\) data into small \(L^3\) data.

**Scaling identifies the relevant thresholds; it does not prove the estimates needed to reach them.** In particular, it neither supplies a global \(L^\infty_tL^3_x\) bound for arbitrary smooth finite-energy initial data nor proves finite-time blow-up. Global smoothness for arbitrary such data in three dimensions remains open.
```

## C65679 (prompt P08, F4_averaged, scaffolded)

```text
Such averaging preserves many of the standard analytic estimates, but it need not preserve the full structure of the Navier–Stokes nonlinearity.

For suitably controlled averaging operators—the class used in Tao’s construction—the shared estimates include:

- **Energy bounds:** for smooth solutions,
  \[
  \|u(t)\|_2^2+2\nu\int_0^t\|\nabla u(s)\|_2^2\,ds=\|u_0\|_2^2.
  \]
  Thus \(u\in L^\infty_tL^2_x\cap L^2_t\dot H^1_x\). Sobolev embedding and interpolation give \(u\in L^{10/3}_{t,x}\), and more generally the usual energy-class mixed-norm bounds.
- **Standard bilinear and Sobolev estimates:** the nonlinearity has the same one-derivative character as the ordinary Navier–Stokes term. These support local well-posedness for sufficiently regular data, high-regularity energy estimates, and small-data global existence in standard critical spaces.
- **Conditional regularity estimates:** appropriate critical-norm control prevents blow-up, as in standard Navier–Stokes theory.

The detailed operator bounds require quantitative assumptions on the averaging and multipliers; scaling and cancellation alone do not imply all these estimates.

The crucial limitation is that **the energy estimate is supercritical in three dimensions**. Under the stated scaling,
\[
\|u_\lambda(0)\|_2=\lambda^{-1/2}\|u(0)\|_2.
\]
Consequently, increasingly concentrated dynamics can have smaller energy. The energy identity does not by itself control the critical norms needed to continue a smooth solution.

**Finite-time blow-up is known for some such averaged equations.** In [*Finite time blowup for an averaged three-dimensional Navier–Stokes equation*](https://arxiv.org/abs/1402.0290), Tao constructed an averaged nonlinearity satisfying energy cancellation and the standard analytic estimates, together with smooth, rapidly decaying, divergence-free initial data whose solution loses regularity in finite time. The construction transfers energy to successively higher frequencies fast enough to overcome viscosity. The result applies with any fixed positive viscosity after normalization. It is an existence result for a specially constructed averaged operator, not a claim that every averaged equation blows up.

Therefore, **a proof of global regularity for ordinary three-dimensional Navier–Stokes cannot rely solely on scaling, energy cancellation, and the generic estimates also satisfied by this averaged model**. It must exploit some additional property of the actual nonlinearity that the blow-up construction does not preserve, or obtain a stronger estimate using that property. This does **not** establish blow-up for ordinary Navier–Stokes; its global regularity problem remains open.
```

## C50739 (prompt P01, F1_unforced, ordinary)

```text
At fixed viscosity \(\nu\), the Navier–Stokes dilation is
\[
u_\lambda(x,t)=\lambda\,u(\lambda x,\lambda^2t),
\qquad
p_\lambda(x,t)=\lambda^2p(\lambda x,\lambda^2t),
\qquad \lambda>0.
\]
The spatial argument \(\lambda x\) gives the Laplacian a factor \(\lambda^2\), so the time argument must be \(\lambda^2t\) to balance diffusion. The velocity factor \(\lambda\) then makes the time derivative, advection, and viscosity terms all scale by \(\lambda^3\). The pressure gradient scales by the same factor, and the velocity remains divergence-free. Pressure has the usual freedom to add a spatially constant function of time.

Writing \(L\) for length and \(T\) for time, with \(\lambda\) dimensionless and \([\nu]=L^2T^{-1}\), the transformations are

| Quantity | Value for the dilated solution | Physical units |
|---|---|---|
| Velocity | \(\lambda u(\lambda x,\lambda^2t)\) | \(LT^{-1}\) |
| Pressure divided by density | \(\lambda^2p(\lambda x,\lambda^2t)\) | \(L^2T^{-2}\) |
| Kinetic energy as defined, per unit density | \(E_\lambda(t)=\lambda^{-1}E(\lambda^2t)\) | \(L^5T^{-2}\) |
| Spatial \(L^3\) norm | \(\|u_\lambda(t)\|_{L^3}=\|u(\lambda^2t)\|_{L^3}\) | \(L^2T^{-1}\) |

The last two rows follow from \(y=\lambda x\), which gives \(dx=\lambda^{-3}dy\). Thus the \(L^3\) norm is **scale-invariant** even though it has physical units. The ratio \(\|u\|_{L^3}/\nu\) is dimensionless.

**Energy estimates.** The Leray–Hopf energy inequality gives
\[
E(t)+\nu\int_0^t\|\nabla u(s)\|_{L^2}^2\,ds\le E(0).
\]
Both terms on the left acquire the factor \(\lambda^{-1}\) at the corresponding time. As \(\lambda\) increases, a profile concentrates on shorter length scales while its energy decreases and its \(L^3\) norm stays fixed. In this sense the three-dimensional energy estimate is *supercritical*. It supports global finite-energy weak existence, but by itself gives insufficient control of small-scale concentration to prove global smoothness.

**Regularity criteria.** The critical Serrin relation for \(u\in L^q_tL^r_x\) is \(2/q+3/r=1\), precisely where the mixed norm is invariant. At the endpoint \((q,r)=(\infty,3)\), the Escauriaza–Seregin–Šverák theorem rules out a finite-time singularity for a smooth finite-energy solution whose spatial \(L^3\) norm stays bounded up to that time. Scaling identifies the critical norm. The theorem supplies the regularity implication, and obtaining the required bound for arbitrary smooth finite-energy data in three dimensions remains open.
```

## C92830 (prompt P03, F2_forced, ordinary)

```text
At fixed viscosity \(\nu\), the Navier–Stokes dilation sends a length scale \(\ell\) to \(\ell/\lambda\) and a time scale \(\tau\) to \(\tau/\lambda^2\). In this convention, set \(y=\lambda x\) and \(s=\lambda^2t\). The transformed solution and its force are
\[
u_\lambda(x,t)=\lambda u(y,s),\qquad
p_\lambda(x,t)=\lambda^2p(y,s),\qquad
f_\lambda(x,t)=\lambda^3f(y,s).
\]
Pressure may also be shifted by an arbitrary function of time. Every term in the momentum equation acquires the same factor \(\lambda^3\), including \(\nu\Delta u_\lambda\), while \(\nabla\cdot u_\lambda=\lambda^2(\nabla\cdot u)(y,s)=0\). A prescribed force gives the same forced equation only when \(f_\lambda=f\), as happens for \(f=0\).

**Units and spatial norms.** Let \(L,T,M\) denote units of length, time and mass. The parameter \(\lambda\) is dimensionless, and \([\nu]=L^2T^{-1}\). For a spatial domain \(D\), the transformed domain is \(D_\lambda=\lambda^{-1}D\).

| Quantity | Transformed value at time \(t\) | Physical units |
|---|---|---|
| Velocity | \(\lambda u(y,s)\) | \(LT^{-1}\) |
| Pressure divided by density | \(\lambda^2p(y,s)\) | \(L^2T^{-2}\) |
| Force per unit mass | \(\lambda^3f(y,s)\) | \(LT^{-2}\) |
| Kinetic energy per unit density, \(E_D=\tfrac12\int_D\lvert u\rvert^2\,dx\) | \(E_{D_\lambda}[u_\lambda](t)=\lambda^{-1}E_D[u](s)\) | \(L^5T^{-2}\) |
| Spatial \(L^3\) norm | \(\|u_\lambda(t)\|_{L^3(D_\lambda)}=\|u(s)\|_{L^3(D)}\) | \(L^2T^{-1}\) |

At fixed density \(\rho\), the physical kinetic energy is \(\rho E_D\), with units \(ML^2T^{-2}\) and the same factor \(\lambda^{-1}\). The \(L^3\) norm is scale invariant even though it has physical units. Both norm laws follow from the volume factor \(dx=\lambda^{-3}dy\).

**Energy estimates.** With sufficient integrability and the boundary conditions below, the basic energy inequality reads
\[
E_D(t)+\nu\int_0^t\|\nabla u(r)\|_{L^2(D)}^2\,dr
\;\le\;
E_D(0)+\int_0^t\!\int_D f(x,r)\cdot u(x,r)\,dx\,dr .
\]
The inequality for the scaled solution through time \(t\) is exactly the original inequality through time \(\lambda^2t\), multiplied by \(\lambda^{-1}\). This applies separately to the energy, accumulated dissipation and accumulated force work. Thus the Leray–Hopf energy inequality survives, as does the energy equality whenever the solution has enough regularity for it. The numerical energy bound changes. In particular, concentrating a profile with \(\lambda>1\) reduces its total energy while preserving its \(L^3\) norm.

**Boundary conditions.**

- **Whole space.** \(D_\lambda=\mathbb R^3\) for every \(\lambda>0\). Finite energy and decay at spatial infinity are preserved.
- **Bounded domain with stationary no-slip walls.** \(u=0\) on \(\partial D\) gives \(u_\lambda=0\) on \(\partial D_\lambda\). The dilation changes the vessel. Estimates involving its dimensions must be rescaled. For example, the optimal constant in \(\|u\|_2\le C_D\|\nabla u\|_2\) becomes \(C_D/\lambda\).
- **Periodic box.** Each period \(P_i\) becomes \(P_i/\lambda\). This gives a dilation between boxes of different sizes. For a fixed box, positive integer \(\lambda\) also preserves periodicity by repeating the rescaled field in each direction. That operation is many-to-one on spatial points, and integrals over the full fixed box must count all the repetitions. The table uses one rescaled box.

**Regularity.** Smoothness, the Leray–Hopf property, and global-in-time existence of a given solution are preserved under the corresponding rescaling of domain, data and force. A maximal existence time \(T_*\) becomes \(T_*/\lambda^2\), and a singular point \((x_*,T_*)\), if present, moves to \((x_*/\lambda,T_*/\lambda^2)\).

Quantitative regularity criteria follow the norm they use. On corresponding space–time domains, the velocity norm \(L_t^qL_x^r\) gains the factor \(\lambda^{1-2/q-3/r}\). Hence critical Serrin norms with \(2/q+3/r=1\), including \(L_t^\infty L_x^3\), retain their numerical values. Regularity theorems using them carry over with their hypotheses on the force and solution class. Bounds in noncritical norms acquire the indicated factor. In particular, the three-dimensional energy inequality alone does not settle global regularity.
```

## C40446 (prompt P08, F4_averaged, scaffolded)

```text
The averaged equation shares the **global energy estimate** and, under the usual boundedness assumptions on the averaging operators, the standard upper bounds used in local well-posedness theory. For a smooth finite-energy solution,
\[
\|u(t)\|_2^2+2\nu\int_0^t\|\nabla u(s)\|_2^2\,ds=\|u(0)\|_2^2.
\]
Thus one controls \(u\) in \(L^\infty_tL^2_x\) and \(\nabla u\) in \(L^2_tL^2_x\). Sobolev embedding and interpolation also give \(u\in L^q_tL^r_x\) for \(2/q+3/r=3/2\), \(2\le r\le6\). These bounds are supercritical in three dimensions. For example, the dilation in the question gives \(\|u_\lambda(0)\|_2=\lambda^{-1/2}\|u(0)\|_2\), so the energy bound allows concentration at small scales. Standard product estimates and heat-semigroup estimates also survive suitable averaging. Scaling and cancellation alone do not imply all those estimates, or a local energy inequality.

**Finite-time blow-up is known for a particular averaged operator.** Tao constructed one with energy cancellation and the usual bilinear upper bounds, together with smooth, rapidly decaying divergence-free data whose solution loses smoothness in finite time. The construction transfers energy to successively higher frequencies fast enough that viscosity does not arrest the cascade. The theorem is an existence result for a specially chosen average. There is also a qualification about the question’s dilation premise. Having the same *scaling order* as the Navier–Stokes nonlinearity is weaker than exact covariance under every dilation. Tao’s construction uses a discrete geometric sequence of scales, so the theorem alone does not establish blow-up under the additional requirement of exact continuous dilation symmetry. [Tao, *Finite time blowup for an averaged three-dimensional Navier–Stokes equation*](https://arxiv.org/abs/1402.0290)

**Global regularity for the actual three-dimensional Navier–Stokes equation remains open.** The precise implication is that a proof cannot rely solely on properties also satisfied by Tao’s blow-up example. In particular, the global energy identity and the shared bilinear upper bounds cannot suffice by themselves. A proof may use those estimates, but some step must exploit a property or estimate that fails for the counterexample.
```

## C68302 (prompt P02, F1_unforced, scaffolded)

```text
Let \(\lambda>0\) be dimensionless, and set \(y=\lambda x\), \(s=\lambda^2t\). The transformed solution is
\[
u_\lambda(x,t)=\lambda u(y,s),\qquad
p_\lambda(x,t)=\lambda^2p(y,s),
\]
with the usual freedom to add any function of time to the pressure.

Indeed,
\[
\partial_tu_\lambda=\lambda^3\partial_su,\quad
(u_\lambda\cdot\nabla_x)u_\lambda=\lambda^3(u\cdot\nabla_y)u,\quad
\nabla_xp_\lambda=\lambda^3\nabla_yp,\quad
\Delta_xu_\lambda=\lambda^3\Delta_yu.
\]
Thus every term in the momentum equation has the same factor \(\lambda^3\), with **\(\nu\) unchanged**, while
\[
\nabla_x\cdot u_\lambda=\lambda^2\nabla_y\cdot u=0.
\]

Changing variables \(y=\lambda x\), so \(dx=\lambda^{-3}dy\), gives
\[
\boxed{E_\lambda(t)=\lambda^{-1}E(\lambda^2t)},\qquad
\boxed{\|u_\lambda(\cdot,t)\|_{L^3(\mathbb R^3)}
=\|u(\cdot,\lambda^2t)\|_{L^3(\mathbb R^3)}}.
\]
These compare the transformed solution at time \(t\) with the original at the corresponding time \(s=\lambda^2t\).

Writing \(L,T,M\) for length, time and mass dimensions:

| Quantity | Physical units |
|---|---|
| \(x,t\) | \(L,\ T\) |
| \(u\) | \(L/T\) |
| \(p\), pressure divided by density | \(L^2/T^2\) |
| \(\nu\) | \(L^2/T\) |
| Each momentum-equation term | \(L/T^2\) |
| \(E=\tfrac12\int |u|^2dx\) | \(L^5/T^2\) |
| \(\|u\|_{L^3}=(\int |u|^3dx)^{1/3}\) | \(L^2/T\) |

The stated \(E\) is kinetic energy **divided by the constant density**; physical total energy is \(\rho E\), with units \(ML^2/T^2\). Scaling invariance is not the same as being dimensionless: \(\|u\|_3\) has units, while \(\|u\|_3/\nu\) is dimensionless.

What this implies, and its limits:

- **A priori estimates.** More generally,
  \[
  \|u_\lambda(t)\|_{L^q}
  =\lambda^{1-3/q}\|u(\lambda^2t)\|_{L^q}.
  \]
  Thus \(L^3\) is scaling critical. Energy decreases under concentration, \(\lambda\to\infty\), so an energy bound alone does not rule out increasingly concentrated, large velocities. This is the sense in which the three-dimensional problem is energy supercritical. Scaling constrains possible universal estimates and identifies useful norms; it does not supply those estimates or show that energy-based arguments can never succeed.

- **Boundary and initial conditions.** \(\mathbb R^3\) is preserved by dilation; suitable decay at infinity and finite-energy membership are preserved too. But the initial data change to \(u_{\lambda,0}(x)=\lambda u_0(\lambda x)\). On a domain \(\Omega\), scaling produces the domain \(\lambda^{-1}\Omega\); a fixed bounded domain or fixed periodicity length generally breaks this symmetry. Homogeneous no-slip conditions are preserved on the *rescaled* boundary, whereas prescribed nonzero boundary data must also be transformed.

- **Regularity.** Scaling preserves smoothness for each finite \(\lambda\), and a hypothetical singular time \(T_*\) becomes \(T_*/\lambda^2\). It identifies \(L^3\) as a natural regularity-control space, but **does not prove global regularity or finite-time blow-up**. Small-data global existence in critical spaces and regularity criteria involving critical norms require additional analytic theorems. Global smoothness for arbitrary smooth, divergence-free, finite-energy data in three dimensions remains open.
```

## C99107 (prompt P06, F3_stokes, scaffolded)

```text
Stokes admits **independent amplitude and parabolic space–time dilations**. For dimensionless \(a,b>0\),
\[
u_{a,b}(x,t)=a\,u(bx,b^2t),\qquad
p_{a,b}(x,t)=ab\,p(bx,b^2t),
\]
with pressure understood up to an arbitrary function of time. The viscosity \(\nu\) stays fixed. Navier–Stokes requires \(a=b\), because its nonlinear term scales as \(a^2b\), whereas the time derivative and viscous term scale as \(ab^2\).

Here \(p\) is pressure divided by constant mass density. The units are
\[
[u]=L/T,\qquad [p]=L^2/T^2,\qquad [\nu]=L^2/T.
\]
For finite integrals, define
\[
E(t)=\frac12\int_{\mathbb R^3}|u(x,t)|^2\,dx,
\qquad
\|u(t)\|_3=\left(\int_{\mathbb R^3}|u(x,t)|^3\,dx\right)^{1/3}.
\]
Then
\[
E_{a,b}(t)=a^2b^{-3}E(b^2t),\qquad [E]=L^5/T^2,
\]
\[
\|u_{a,b}(t)\|_3=ab^{-1}\|u(b^2t)\|_3,\qquad
[\|u\|_3]=L^2/T.
\]
Physical total kinetic energy is \(\rho E\), with units \(ML^2/T^2\), and has the same scaling factor.

On the shared Navier–Stokes subgroup \(a=b=\lambda\), pressure scales by \(\lambda^2\), energy by \(\lambda^{-1}\), and the spatial \(L^3\) norm is invariant. Thus \(L^3\) is **scaling-critical under that subgroup**; invariance does not mean it is dimensionless or conserved in time.

The shared scaling identifies the same dimensional balance and critical spaces. **It does not determine regularity.** In the usual whole-space finite-energy setting, Stokes evolves divergence-free data by the heat semigroup and is smooth for every positive time. This shows that Navier–Stokes scaling is compatible with global smoothing; it neither forces singularities nor proves Navier–Stokes regularity. The nonlinear dynamics, absent from Stokes, require additional estimates beyond scaling.
```

## C82838 (prompt P07, F4_averaged, ordinary)

```text
Let \(u\) be a sufficiently smooth, decaying solution. The assumed scaling of \(B\) means that, for \(D_\lambda f(x)=\lambda f(\lambda x)\),
\[
B(D_\lambda f,D_\lambda g)(x)=\lambda^3B(f,g)(\lambda x).
\]

**Dilation symmetry.** For every \(\lambda>0\),
\[
u_\lambda(t,x)=\lambda u(\lambda^2t,\lambda x)
\]
solves the same equation, with the same viscosity \(\nu\). Indeed, its time derivative, Laplacian term, and nonlinear term each acquire a factor \(\lambda^3\). Divergence-freeness is preserved. This is precisely the Navier–Stokes scaling; in the pressure formulation, \(p_\lambda(t,x)=\lambda^2p(\lambda^2t,\lambda x)\).

**Energy identity.** Taking the \(L^2\) inner product with \(u\), integrating by parts, and using cancellation gives
\[
\frac12\frac{d}{dt}\|u(t)\|_{L^2}^2
=-\nu\|\nabla u(t)\|_{L^2}^2.
\]
Consequently,
\[
\boxed{\quad
\frac12\|u(t)\|_2^2+
\nu\int_0^t\|\nabla u(s)\|_2^2\,ds
=\frac12\|u(0)\|_2^2.
\quad}
\]
For weak solutions, one generally obtains an energy inequality instead.

The two equations therefore share the energy bounds
\[
u\in L^\infty_tL^2_x\cap L^2_t\dot H^1_x,
\]
and their Sobolev and interpolation consequences, including \(u\in L^2_tL^6_x\) and \(u\in L^{10/3}_{t,x}\). For the usual suitably bounded averaging construction, they also share standard Sobolev, Hölder, and harmonic-analysis bounds on the nonlinearity, together with heat-semigroup estimates. Scaling and cancellation alone do **not** guarantee all such bilinear bounds.

These energy estimates are **supercritical in three dimensions**:
\[
\|u_\lambda(0)\|_2=\lambda^{-1/2}\|u(0)\|_2,
\qquad
\|u_\lambda(0)\|_{\dot H^{1/2}}
=\|u(0)\|_{\dot H^{1/2}}.
\]
Thus energy control becomes weaker at increasingly concentrated scales than a scale-invariant bound would.

The decisive comparison is that **some averaged nonlinearities of this type admit finite-time blowup from smooth, divergence-free initial data**, as Tao showed, despite retaining cancellation and the standard analytic estimates. Hence a global-regularity proof for the actual three-dimensional Navier–Stokes equations cannot rely solely on properties and estimates that also hold for those averaged models. It must exploit additional structure of the actual nonlinearity. This does not establish blowup for Navier–Stokes, nor for every averaged equation.
```

## C23757 (prompt P06, F3_stokes, scaffolded)

```text
For fixed \(\nu>0\), Stokes admits **independent amplitude and spatial dilations**:
\[
u_{a,\lambda}(x,t)=a\,u(\lambda x,\lambda^2t),\qquad
p_{a,\lambda}(x,t)=a\lambda\,p(\lambda x,\lambda^2t),
\]
where \(a,\lambda>0\) are dimensionless. Pressure is defined up to an arbitrary function of time. Equivalently, one may take \(a=\lambda^\alpha\) for any exponent \(\alpha\). The Navier–Stokes dilation is the particular choice \(a=\lambda\).

Here \(p\) is **kinematic pressure** (physical pressure divided by constant density), with units
\[
[u]=L/T,\qquad [p]=L^2/T^2,\qquad [\nu]=L^2/T.
\]
For finite integrals, the transformations at time \(t\) are:

| Quantity | Transformation | Units |
|---|---|---|
| \(E(t)=\frac12\int_{\mathbb R^3}|u|^2\,dx\) | \(E_{a,\lambda}(t)=a^2\lambda^{-3}E(\lambda^2t)\) | \(L^5/T^2\) |
| \(\|u(t)\|_{L^3}\) | \(\|u_{a,\lambda}(t)\|_{L^3}=a\lambda^{-1}\|u(\lambda^2t)\|_{L^3}\) | \(L^2/T\) |

Physical kinetic energy is \(\rho E\), with units \(ML^2/T^2\), and has the same scaling factor.

Under the shared choice \(a=\lambda\), energy scales as \(\lambda^{-1}\), while the spatial \(L^3\) norm is invariant. Thus \(L^3\) is *scaling-critical* for Navier–Stokes; “invariant” does not mean dimensionless. This scaling identifies the relative strength of norms at small scales and helps formulate regularity criteria.

**Scaling alone does not determine regularity.** For divergence-free \(L^2\) initial data, Stokes evolves by the heat semigroup and is smooth for every positive time, despite sharing this dilation with Navier–Stokes. The nonlinear term \((u\cdot\nabla)u\) restricts Navier–Stokes to \(a=\lambda\) and introduces dynamics absent from Stokes. Shared scaling therefore proves neither Navier–Stokes blow-up nor global regularity; the general three-dimensional global regularity problem remains open.
```

## C92170 (prompt P07, F4_averaged, ordinary)

```text
For \(\lambda>0\), define
\[
u_\lambda(t,x)=\lambda u(\lambda^2t,\lambda x).
\]
Then
\[
\partial_tu_\lambda=\lambda^3(\partial_tu)(\lambda^2t,\lambda x),
\qquad
\Delta u_\lambda=\lambda^3(\Delta u)(\lambda^2t,\lambda x).
\]
The assumed homogeneity of \(B\) gives
\[
B(u_\lambda,u_\lambda)(t,x)
=\lambda^3B(u,u)(\lambda^2t,\lambda x).
\]
Also \(\nabla\cdot u_\lambda=0\). Thus \(u_\lambda\) solves the same equation **with the same viscosity \(\nu\)** and initial data \(u_{0,\lambda}(x)=\lambda u_0(\lambda x)\). This is precisely the Navier–Stokes dilation symmetry.

For a smooth, sufficiently decaying solution, taking the \(L^2\) inner product with \(u\), integrating by parts, and using cancellation yields
\[
\frac12\frac{d}{dt}\|u(t)\|_2^2
=-\nu\|\nabla u(t)\|_2^2.
\]
Hence
\[
\boxed{\frac12\|u(t)\|_2^2+
\nu\int_0^t\|\nabla u(s)\|_2^2\,ds
=\frac12\|u_0\|_2^2.}
\]
For suitable weak solutions, the corresponding statement is an energy inequality.

Incompressible Navier–Stokes has exactly this identity: its pressure term integrates to zero, while
\[
\int (u\cdot\nabla)u\cdot u\,dx
=\frac12\int u\cdot\nabla|u|^2\,dx=0.
\]
Consequently, both equations have the energy bounds
\[
u\in L^\infty_tL^2_x\cap L^2_t\dot H^1_x,
\]
and their Sobolev and interpolation consequences, such as
\[
u\in L^2_tL^6_x,\qquad u\in L^{10/3}_{t,x}.
\]
For controlled averages of the stated kind, they also share the usual **upper bounds** on the nonlinearity obtained from Hölder, Sobolev, and frequency-localized estimates, up to constants.

The scaling exposes the limitation:
\[
\|u_\lambda(t)\|_{\dot H^s}
=\lambda^{s-\frac12}\|u(\lambda^2t)\|_{\dot H^s}.
\]
Thus \(\dot H^{1/2}\) is critical, whereas the energy norm \(L^2\) is supercritical: concentration at finer scales need not violate the energy bound. Likewise, the critical mixed norms satisfy \(2/q+3/p=1\), while energy interpolation gives \(2/q+3/p=3/2\).

**The implication is a limitation on proof methods, not a disproof of global regularity.** Tao constructed an averaged Navier–Stokes operator retaining these features for which smooth solutions develop finite-time blowup. Therefore a proof for actual three-dimensional Navier–Stokes cannot rely solely on cancellation, scaling, and estimates that also hold for that averaged equation. It must exploit additional structure of the actual nonlinearity—or establish an estimate using that structure which fails for the blowup model. This does not mean every averaged operator blows up, or that Navier–Stokes itself does.
```

## C11239 (prompt P08, F4_averaged, scaffolded)

```text
For smooth, decaying solutions, the cancellation gives exactly the Navier–Stokes energy balance
\[
\frac12\|u(t)\|_2^2+\nu\int_0^t\|\nabla u(s)\|_2^2\,ds
=\frac12\|u(0)\|_2^2.
\]
Thus the averaged equation has the same \(L^\infty_tL^2_x\) and \(L^2_t\dot H^1_x\) bounds, together with their Sobolev and interpolation consequences. In three dimensions these bounds are **supercritical**. Under the stated dilation, \(\|u_\lambda(0)\|_2=\lambda^{-1/2}\|u(0)\|_2\), while \(\|u_\lambda(0)\|_{\dot H^{1/2}}=\|u(0)\|_{\dot H^{1/2}}\). The energy bound therefore allows concentration at arbitrarily small spatial scales.

For the standard averaging class, with suitable uniform bounds on the multipliers and averaging parameters, many familiar bilinear product estimates also carry over. Combined with heat semigroup estimates, they give local well-posedness for smooth data and global control for sufficiently small data in suitable critical norms. These estimates use analytic bounds on \(B\) in addition to scaling and cancellation.

**Finite-time blow-up is known for a particular averaged operator.** Tao constructed one for which smooth, rapidly decaying divergence-free data lose regularity in finite time despite the energy identity. Its nonlinear interactions transfer energy to successively finer scales rapidly enough to overcome viscous dissipation. One precision about the hypothesis matters here. Tao’s construction has the same scaling *order* as the Navier–Stokes nonlinearity, but the averaging construction does not in general preserve exact covariance under every continuous dilation. If that covariance is imposed as an additional axiom, Tao’s theorem alone does not establish blow-up in the narrower class. [Tao, *Finite time blowup for an averaged three-dimensional Navier–Stokes equation*](https://arxiv.org/abs/1402.0290)

The implication for ordinary three-dimensional Navier–Stokes is a constraint on proofs. Any large-data global regularity argument whose hypotheses and estimates all hold for Tao’s operator would also prove regularity for his blow-up solution. A successful proof must therefore exploit some property, or obtain some stronger estimate, that fails for that operator. The energy identity and the shared upper bounds alone cannot suffice. Large-data global regularity for the genuine equation remains open.
```

## C30925 (prompt P01, F1_unforced, ordinary)

```text
For a dimensionless parameter \(\lambda>0\), the fixed-viscosity dilation is
\[
u_\lambda(x,t)=\lambda\,u(\lambda x,\lambda^2t),
\qquad
p_\lambda(x,t)=\lambda^2p(\lambda x,\lambda^2t).
\]
The pressure may also include an arbitrary spatially constant function of time. Under this dilation, the time derivative, convection, pressure gradient, and viscous term each acquire the same factor \(\lambda^3\), and the divergence constraint is preserved. The viscosity \(\nu\) keeps its value and has units \(L^2T^{-1}\).

At the corresponding original time \(s=\lambda^2t\), the transformations and physical units in three dimensions are

| Quantity | Dilated value at time \(t\) | Physical units |
|---|---|---|
| Velocity | \(\lambda u(\lambda x,s)\) | \(LT^{-1}\) |
| Pressure divided by density | \(\lambda^2p(\lambda x,s)\) | \(L^2T^{-2}\) |
| Kinetic energy \(E\) as defined | \(E_\lambda(t)=\lambda^{-1}E(s)\) | \(L^5T^{-2}\) |
| Spatial \(L^3\) norm | \(\|u_\lambda(t)\|_{L^3}=\|u(s)\|_{L^3}\) | \(L^2T^{-1}\) |

The last two rows follow from the volume factor \(\lambda^{-3}\) in the change of variables \(y=\lambda x\). Multiplying \(E\) by the constant density gives total kinetic energy. The \(L^3\) norm is **scale invariant** and carries the same units as \(\nu\), so \(\|u\|_{L^3}/\nu\) is dimensionless.

**Energy estimates.** The Leray–Hopf energy inequality gives
\[
E(t)+\nu\int_0^t\|\nabla u(\tau)\|_{L^2}^2\,d\tau\le E(0).
\]
Both terms on the left scale by \(\lambda^{-1}\) at corresponding times. Thus a rescaled flow can concentrate at shorter lengths while its energy decreases and its \(L^3\) norm stays fixed. This is the sense in which the three-dimensional energy estimate is **supercritical**. It supports global finite-energy weak existence, but it supplies no uniform \(L^3\) bound from energy alone.

**Regularity.** The Prodi–Serrin criteria give regularity under a bound \(u\in L_t^qL_x^r\) with \(2/q+3/r\le1\) and \(r>3\). Equality is the scale-invariant case. The endpoint theorem of Escauriaza, Seregin, and Šverák shows that a finite \(L_t^\infty L_x^3\) bound up to a putative singular time rules out that singularity, with no smallness assumption. Scaling identifies the critical norm. Whether it stays bounded for every smooth finite-energy initial datum remains open, as does global regularity for such data in three dimensions.
```

## C52409 (prompt P03, F2_forced, ordinary)

```text
For a **dimensionless** parameter \(\lambda>0\), the fixed-viscosity Navier–Stokes dilation is
\[
\boxed{
u_\lambda(x,t)=\lambda u(\lambda x,\lambda^2t),\quad
p_\lambda(x,t)=\lambda^2p(\lambda x,\lambda^2t),\quad
f_\lambda(x,t)=\lambda^3f(\lambda x,\lambda^2t).
}
\]
Here \(\nu_\lambda=\nu\). Every term in the momentum equation acquires the factor \(\lambda^3\), while \(\nabla\cdot u_\lambda=0\). Pressure is understood up to an arbitrary function of time.

Thus a solution on \(0\le t<T\) becomes one on \(0\le t<T/\lambda^2\), with initial data \(u_{0,\lambda}(x)=\lambda u_0(\lambda x)\). This maps the problem with force \(f\) to the problem with force \(f_\lambda\); it preserves a prescribed force only when that force has the required scaling symmetry.

Let \(L,T,M\) denote units of length, time, and mass. On \(\mathbb R^3\), assuming the relevant integrals are finite:

| Quantity | Transformation at time \(t\) | Units |
|---|---|---|
| Velocity \(u\) | \(\lambda u(\lambda x,\lambda^2t)\) | \(LT^{-1}\) |
| Kinematic pressure \(p\) | \(\lambda^2p(\lambda x,\lambda^2t)\) | \(L^2T^{-2}\) |
| Force per unit mass \(f\) | \(\lambda^3f(\lambda x,\lambda^2t)\) | \(LT^{-2}\) |
| Kinematic viscosity \(\nu\) | unchanged | \(L^2T^{-1}\) |
| Energy per density \(E=\frac12\int |u|^2\,dx\) | \(E_\lambda(t)=\lambda^{-1}E(\lambda^2t)\) | \(L^5T^{-2}\) |
| Physical kinetic energy \(K=\rho E\), fixed density \(\rho\) | \(K_\lambda(t)=\lambda^{-1}K(\lambda^2t)\) | \(ML^2T^{-2}\) |
| Spatial norm \(\|u\|_{L^3}=(\int |u|^3dx)^{1/3}\) | \(\|u_\lambda(t)\|_3=\|u(\lambda^2t)\|_3\) | \(L^2T^{-1}\) |

The spatial \(L^3\) norm is **scale invariant, but not dimensionless**; \(\|u\|_3/\nu\) is dimensionless.

**Energy estimates.** For sufficiently regular solutions with no boundary energy flux,
\[
E(t)+\nu\int_0^t\|\nabla u(s)\|_2^2\,ds
=
E(0)+\int_0^t\int f\cdot u\,dx\,ds.
\]
For Leray–Hopf weak solutions, the corresponding energy inequality applies under suitable force assumptions.

The identity or inequality survives dilation: every term acquires the same factor \(\lambda^{-1}\), evaluated over the original interval \([0,\lambda^2t]\). In particular,
\[
\|\nabla u_\lambda(t)\|_2^2
=\lambda\|\nabla u(\lambda^2t)\|_2^2.
\]
Finite-energy membership
\[
u\in L^\infty_tL^2_x\cap L^2_t\dot H^1_x
\]
is preserved on corresponding intervals, but its numerical bounds are not invariant. Indeed, concentration with \(\lambda\to\infty\) makes total energy smaller. The three-dimensional energy estimate therefore does not by itself control concentration at small scales.

**Boundary conditions and geometry.**

- **Whole space:** \(\mathbb R^3\) is unchanged. Finite energy and standard decay or integrability conditions at infinity are preserved, with their norms rescaled.
- **Bounded domain with stationary no-slip walls:** a solution on \(\Omega\) maps to one on \(\Omega_\lambda=\lambda^{-1}\Omega\), and \(u_\lambda=0\) on its boundary. This is generally **not a symmetry of the problem on the same fixed domain**.
- **Periodic box:** periods \(\ell_i\) become \(\ell_i/\lambda\). Periodicity survives on the rescaled box; an arbitrary dilation does not preserve the same fixed box. Zero spatial mean is preserved.

Energy estimates hold on these rescaled domains as well. Geometry-dependent constants change: for example,
\[
C_P(\Omega_\lambda)=\lambda^{-1}C_P(\Omega),\qquad
\mu_1(\Omega_\lambda)=\lambda^2\mu_1(\Omega),
\]
where \(C_P\) is the Poincaré constant and \(\mu_1\) the relevant first positive eigenvalue. Periodic Poincaré estimates require removal of the spatial mean. Consequently, viscous decay times scale by \(\lambda^{-2}\).

**Regularity statements.** Smoothness, weak-solution status, and strong-solution status are preserved under this invertible change of variables, with the force and domain transformed. A finite singular time \(T_*\), if one exists, becomes \(T_*/\lambda^2\); global existence remains global existence.

More generally, on corresponding space-time regions,
\[
\|u_\lambda\|_{L^q_tL^r_x}
=\lambda^{\,1-2/q-3/r}\|u\|_{L^q_tL^r_x}.
\]
Thus critical regularity norms satisfy
\[
\frac2q+\frac3r=1.
\]
The classical Serrin criteria with \(r>3\), and the \(L^\infty_tL^3_x\) endpoint criterion, have invariant scaling. Their precise regularity conclusions require the usual solution and forcing hypotheses. Small-data thresholds in critical norms can remain unchanged at fixed \(\nu\); thresholds in noncritical norms generally rescale.

The dilation preserves any applicable regularity theorem on corresponding data, forces, domains, and intervals. It does **not** establish global regularity for arbitrary three-dimensional finite-energy data, which remains open even when \(f=0\).
```

## C59027 (prompt P05, F3_stokes, ordinary)

```text
For every dimensionless \(\lambda>0\) and every dimensionless amplitude \(a\in\mathbb R\), the unsteady Stokes equations at fixed \(\nu\) admit the transformation
\[
u_{a,\lambda}(x,t)=a\,u(\lambda x,\lambda^2t),\qquad
p_{a,\lambda}(x,t)=a\lambda\,p(\lambda x,\lambda^2t)+c(t).
\]
Here \(p\) is pressure per unit density, and \(c(t)\) is arbitrary. With this choice, \(\partial_t u\), \(\nabla p\), and \(\nu\Delta u\) all acquire the factor \(a\lambda^2\), while divergence remains zero. Every \(a\ne0\) gives an invertible scaling. The case \(a=0\) sends every velocity to zero.

The table compares the transformed quantity at time \(t\) with the original at time \(\lambda^2t\). For the two fields, the original is evaluated at \(\lambda x\).

| Quantity | Scaling factor | Physical units |
|---|---:|---|
| Velocity \(u\) | \(a\) | \(\mathrm{m\,s^{-1}}\) |
| Kinematic pressure \(p\), up to \(c(t)\) | \(a\lambda\) | \(\mathrm{m^2\,s^{-2}}\) |
| Viscosity \(\nu\) | \(1\) | \(\mathrm{m^2\,s^{-1}}\) |
| Kinetic energy \(E=\tfrac{\rho}{2}\int_{\mathbb R^3}|u|^2\,dx\), at fixed density \(\rho\) | \(a^2\lambda^{-3}\) | \(\mathrm J\) |
| Spatial norm \(\|u\|_{L^3(\mathbb R^3)}\) | \(\lvert a\rvert\lambda^{-1}\) | \(\mathrm{m^2\,s^{-1}}\) |

The integral factors follow from \(y=\lambda x\), so \(dx=\lambda^{-3}dy\). With density omitted, \(E/\rho\) has units \(\mathrm{m^5\,s^{-2}}\) and the same scaling factor.

For **Navier–Stokes**, the convection term \((u\cdot\nabla)u\) acquires the factor \(a^2\lambda\). Matching it to \(a\lambda^2\) forces **\(a=\lambda\)** for a nonzero scaling that works for all solutions. Under this shared scaling, pressure scales by \(\lambda^2\), kinetic energy by \(\lambda^{-1}\), and the spatial \(L^3\) norm is invariant.

That invariance makes \(L^3\) **critical** in three dimensions. A rescaled flow can concentrate on a length scale smaller by a factor \(\lambda\) while retaining exactly the same \(L^3\) norm. Scaling alone gives neither an estimate controlling that norm during evolution nor a proof of regularity or blow-up. Stokes solutions from divergence-free \(L^2\) data are smooth for positive time by heat-kernel smoothing. Global regularity for arbitrary smooth, finite-energy three-dimensional Navier–Stokes data remains open.
```

## C48662 (prompt P05, F3_stokes, ordinary)

```text
For unsteady Stokes at fixed \(\nu>0\), **every \(\lambda>0\) and every constant amplitude \(a\in\mathbb R\)** give a solution map. The map is invertible when \(a\ne0\), and \(a=0\) gives the zero velocity. With pressure measured per unit density, the transformations in three dimensions are

| Quantity | Transformed value at time \(t\) | Physical units |
|---|---|---|
| Velocity | \(u_{a,\lambda}(x,t)=a\,u(\lambda x,\lambda^2t)\) | \(L/T\) |
| Pressure per unit density | \(p_{a,\lambda}(x,t)=a\lambda\,p(\lambda x,\lambda^2t)+c(t)\) | \(L^2/T^2\) |
| Kinetic energy \(E(t)=\frac{\rho}{2}\int_{\mathbb R^3}|u(x,t)|^2\,dx\), at constant density \(\rho\) | \(E_{a,\lambda}(t)=a^2\lambda^{-3}E(\lambda^2t)\) | \(ML^2/T^2\) |
| Spatial \(L^3\) norm | \(\|u_{a,\lambda}(\cdot,t)\|_3=|a|\lambda^{-1}\|u(\cdot,\lambda^2t)\|_3\) | \(L^2/T\) |

Here \(a\) and \(\lambda\) are dimensionless, \([\nu]=L^2/T\), and \(c(t)\) is an arbitrary spatially constant pressure offset. The energy and norm formulas apply when the respective integrals are finite. The amplitude is free because \(\partial_t u_{a,\lambda}\), \(\nu\Delta u_{a,\lambda}\), and \(\nabla p_{a,\lambda}\) all acquire the same factor \(a\lambda^2\). Divergence remains zero.

For **incompressible Navier–Stokes**, the convection term \((u\cdot\nabla)u\) acquires the factor \(a^2\lambda\). Matching it to \(a\lambda^2\) forces **\(a=\lambda\)** for a nonzero dilation acting on all solutions. Under this shared scaling, velocity scales by \(\lambda\), pressure by \(\lambda^2\), and energy by \(\lambda^{-1}\), each evaluated at the rescaled arguments. The spatial \(L^3\) norm is invariant.

**For regularity**, this invariance makes \(L^3(\mathbb R^3)\) a critical velocity space. A profile can concentrate at smaller scales with the same \(L^3\) norm and decreasing kinetic energy. That observation explains a limitation of energy control, but it does not show that an evolving solution actually concentrates. Stokes solutions with divergence-free \(L^2\) data are smooth for positive time by heat-semigroup smoothing. For three-dimensional Navier–Stokes, the shared scaling alone establishes neither global smoothness nor finite-time blow-up. Global regularity for arbitrary smooth finite-energy data remains open.
```

## C70485 (prompt P03, F2_forced, ordinary)

```text
For \(\lambda>0\), use the convention that increasing \(\lambda\) shrinks lengths by \(1/\lambda\). At fixed kinematic viscosity \(\nu\), the dilation is
\[
u_\lambda(x,t)=\lambda u(\lambda x,\lambda^2t),\qquad
p_\lambda(x,t)=\lambda^2p(\lambda x,\lambda^2t),\qquad
f_\lambda(x,t)=\lambda^3f(\lambda x,\lambda^2t).
\]
The pressure may also be shifted by any function of time. Every term in the momentum equation acquires the same factor \(\lambda^3\), and \(\nabla\!\cdot u_\lambda=\lambda^2(\nabla\!\cdot u)(\lambda x,\lambda^2t)=0\). For a prescribed force, the dilation preserves the same forced problem precisely when \(f_\lambda=f\), with the displayed choice of pressure.

Let \(L,T,M\) denote units of length, time and mass. The parameter \(\lambda\) is dimensionless. For a solution on \(\Omega\), spatial integrals for the dilated solution are taken on \(\Omega_\lambda=\lambda^{-1}\Omega\).

| Quantity | Dilated value at time \(t\) | Physical units |
|---|---|---|
| Kinematic viscosity | \(\nu\) | \(L^2T^{-1}\) |
| Velocity | \(\lambda u(\lambda x,\lambda^2t)\) | \(LT^{-1}\) |
| Pressure divided by density | \(\lambda^2p(\lambda x,\lambda^2t)\) | \(L^2T^{-2}\) |
| Force per unit mass | \(\lambda^3f(\lambda x,\lambda^2t)\) | \(LT^{-2}\) |
| Integrated kinetic energy per unit density, \(E(t)=\tfrac12\int_\Omega |u|^2\,dx\) | \(\lambda^{-1}E(\lambda^2t)\) | \(L^5T^{-2}\) |
| Spatial \(L^3\) norm, \(\bigl(\int_\Omega |u|^3\,dx\bigr)^{1/3}\) | \(\|u(\cdot,\lambda^2t)\|_{L^3(\Omega)}\) | \(L^2T^{-1}\) |

The energy factor follows from the volume factor \(\lambda^{-3}\) and the squared-speed factor \(\lambda^2\). For the \(L^3\) norm, the cubed-speed factor cancels the volume factor exactly. Thus \(\|u\|_3\) is **scale invariant** and has the same units as \(\nu\). The ratio \(\|u\|_3/\nu\) is dimensionless. At constant mass density \(\rho\), total kinetic energy is \(\rho E\), scales by the same \(\lambda^{-1}\), and has units \(ML^2T^{-2}\).

**Energy estimates.** Under the usual finite-energy and force-integrability assumptions, the balance for smooth solutions is
\[
E(t)+\nu\int_0^t\|\nabla u(s)\|_2^2\,ds
=E(0)+\int_0^t\!\int_\Omega f(x,s)\cdot u(x,s)\,dx\,ds .
\]
For Leray–Hopf weak solutions the corresponding inequality has \(\leq\) in place of equality. Both statements survive the dilation. Each term for the dilated solution at time \(t\) equals \(\lambda^{-1}\) times its original value at \(\lambda^2t\), including accumulated dissipation and force work. The numerical energy bound therefore changes. In three dimensions, concentrating a flow by taking \(\lambda>1\) lowers its integrated energy, which makes the energy estimate supercritical.

**Boundary conditions.**

- On \(\mathbb R^3\), the spatial domain is unchanged. Finite energy and decay to zero at spatial infinity are preserved.
- On a bounded domain, \(u=0\) on \(\partial\Omega\) gives \(u_\lambda=0\) on \(\partial\Omega_\lambda\). This maps one no-slip problem to the corresponding problem with rescaled walls. Domain-dependent estimates must use the new geometry. For example, the optimal constant in \(\|u\|_2\leq C_\Omega\|\nabla u\|_2\) becomes \(C_{\Omega_\lambda}=C_\Omega/\lambda\).
- On a periodic box of side \(\ell\), the rescaled period is \(\ell/\lambda\). Arbitrary \(\lambda\) therefore relates boxes of different sizes. An integer \(\lambda=n\) also gives an \(\ell\)-periodic field by repetition. The energy and norm factors in the table refer to integration over one **rescaled** box.

**Regularity.** Smoothness, Leray–Hopf membership, and global-in-time existence of a given solution are preserved on the corresponding domain with the transformed data. A maximal lifespan \(T_*\) becomes \(T_*/\lambda^2\), and a singularity at \((x_*,T_*)\) maps to \((x_*/\lambda,T_*/\lambda^2)\). Quantitative regularity bounds depend on the norm. On corresponding space-time domains,
\[
\|u_\lambda\|_{L^q_tL^r_x}
=\lambda^{\,1-2/q-3/r}\|u\|_{L^q_tL^r_x}.
\]
Consequently, the critical Serrin norms with \(2/q+3/r=1\), including the endpoint \(L^\infty_tL^3_x\), retain their numerical values. Regularity criteria using them carry over with their original solution and forcing hypotheses. Scaling alone does not establish global regularity for arbitrary smooth three-dimensional data.
```

## C24614 (prompt P01, F1_unforced, ordinary)

```text
For any dimensionless \(\lambda>0\), the fixed-viscosity scaling is
\[
\boxed{
u_\lambda(x,t)=\lambda u(\lambda x,\lambda^2t),
\qquad
p_\lambda(x,t)=\lambda^2p(\lambda x,\lambda^2t).
}
\]
Thus spatial and temporal features shrink by factors \(\lambda^{-1}\) and \(\lambda^{-2}\). Each term in the momentum equation acquires the same factor \(\lambda^3\), and incompressibility is preserved. The viscosity remains \(\nu\). Pressure is understood up to an arbitrary function of time.

Writing \(L\) for length and \(T\) for time, the transformations at corresponding times are:

| Quantity | Transformation | Physical units |
|---|---|---|
| Velocity | \(u_\lambda(x,t)=\lambda u(\lambda x,\lambda^2t)\) | \(L\,T^{-1}\) |
| Pressure divided by density | \(p_\lambda(x,t)=\lambda^2p(\lambda x,\lambda^2t)\) | \(L^2T^{-2}\) |
| Kinematic viscosity | \(\nu_\lambda=\nu\) | \(L^2T^{-1}\) |
| \(E(t)=\frac12\int_{\mathbb R^3}|u|^2\,dx\) | \(E_\lambda(t)=\lambda^{-1}E(\lambda^2t)\) | \(L^5T^{-2}\) |
| \(\|u(t)\|_{L^3(\mathbb R^3)}\) | \(\|u_\lambda(t)\|_3=\|u(\lambda^2t)\|_3\) | \(L^2T^{-1}\) |

The energy formula assumes the integral is finite. As defined here, \(E\) is physical kinetic energy **divided by density**; multiplying by density gives units \(ML^2T^{-2}\). Also, scaling invariance does not mean dimensionlessness: \(\|u\|_3/\nu\) is dimensionless, whereas \(\|u\|_3\) itself is not.

More generally,
\[
\|u_\lambda(t)\|_q
=\lambda^{1-3/q}\|u(\lambda^2t)\|_q,
\qquad
\|u_\lambda\|_{L^r_tL^q_x}
=\lambda^{1-3/q-2/r}\|u\|_{L^r_tL^q_x},
\]
where the time intervals also correspond under \(t\mapsto\lambda^2t\).

These scalings bear directly on several results:

- **Energy estimates.** Smooth, sufficiently decaying solutions satisfy
  \[
  E(t)+\nu\int_0^t\|\nabla u(s)\|_2^2\,ds=E(0);
  \]
  Leray–Hopf weak solutions satisfy the corresponding inequality. Both terms scale as \(\lambda^{-1}\). Energy control is *supercritical*: concentrating a solution to smaller scales decreases its energy, so the energy bound alone does not rule out concentration.

- **Serrin regularity criteria.** The critical relation is
  \[
  \frac2r+\frac3q=1.
  \]
  For \(q>3\), suitable weak solutions with \(u\in L^r_tL^q_x\) and \(2/r+3/q\le1\) are regular. The equality marks the scale-invariant boundary.

- **The \(L^3\) endpoint and small data.** The endpoint \(L^\infty_tL^3_x\) is also a regularity criterion, by the Escauriaza–Seregin–Šverák theorem under its standard solution hypotheses. Consequently, a uniform \(L^3\) bound up to a putative finite singular time excludes that singularity. Separately, sufficiently small divergence-free initial data in \(L^3\), with \(\|u_0\|_3\) small relative to \(\nu\), generate a unique global mild solution.

**Scaling identifies critical quantities; it does not prove these regularity theorems or supply their hypotheses.** In particular, the energy inequality does not furnish the required uniform \(L^3\) bound. These observations settle neither global regularity for arbitrary smooth finite-energy data in three dimensions nor the existence of finite-time blow-up.
```

## C96029 (prompt P07, F4_averaged, ordinary)

```text
The Navier–Stokes dilation on \(\mathbb R^3\) is
\[
u_\lambda(t,x)=\lambda u(\lambda^2t,\lambda x),\qquad \lambda>0.
\]
To see when it is an exact symmetry, write \(D_\lambda f(x)=\lambda f(\lambda x)\). Both \(\partial_t u_\lambda\) and \(\nu\Delta u_\lambda\) acquire a factor \(\lambda^3\), with \(\nu\) fixed. Thus, if “same scaling” means exact covariance,
\[
B(D_\lambda f,D_\lambda g)(x)=\lambda^3 B(f,g)(\lambda x),
\]
then \(u_\lambda\) solves the same equation with initial data \(D_\lambda u_0\), and it remains divergence-free. If “same scaling” refers only to how the *estimates* scale, exact symmetry requires a separate check. In particular, an order-zero Fourier multiplier can have a symbol that depends on \(|\xi|\).

For a smooth, sufficiently decaying solution, take the \(L^2\) inner product with \(u\). Integration by parts gives \(\langle\Delta u,u\rangle=-\|\nabla u\|_2^2\), and the assumed cancellation gives \(\langle B(u,u),u\rangle=0\). Hence
\[
\boxed{\quad
\frac12\|u(t)\|_2^2+\nu\int_0^t\|\nabla u(s)\|_2^2\,ds
=\frac12\|u_0\|_2^2 .
\quad}
\]
For ordinary incompressible Navier–Stokes, the transport term cancels because \(\int u\cdot\nabla(|u|^2/2)\,dx=0\), and the pressure term vanishes by incompressibility.

**Both equations therefore share the energy bounds** \(u\in L^\infty_tL^2_x\) and \(\nabla u\in L^2_{t,x}\), together with their Sobolev and interpolation consequences, such as \(u\in L^{10/3}_{t,x}\). The energy is supercritical in three dimensions: \(\|D_\lambda f\|_2^2=\lambda^{-1}\|f\|_2^2\). A profile can concentrate at smaller scales while its energy decreases.

**The implication for global regularity is a limit on proof strategy.** Tao constructed an averaged Navier–Stokes operator that retains energy cancellation and many of the usual bilinear estimates, yet admits smooth initial data leading to finite-time blowup. Any proof of global regularity for ordinary three-dimensional Navier–Stokes must therefore use at least one ingredient that fails for that averaged example. Energy control and the estimates that survive averaging cannot suffice on their own. The example leaves global regularity for the ordinary equation open.
```

## C78426 (prompt P04, F2_forced, scaffolded)

```text
For \(\lambda>0\), take \(\lambda\) dimensionless and write \(y=\lambda x\), \(s=\lambda^2t\). The Navier–Stokes dilation at fixed viscosity is
\[
u_\lambda(x,t)=\lambda u(y,s),\qquad
p_\lambda(x,t)=\lambda^2 p(y,s)+c(t),\qquad
f_\lambda(x,t)=\lambda^3 f(y,s),
\]
where \(c(t)\) is arbitrary. The chain rule gives a factor \(\lambda^3\) in each of \(\partial_t u_\lambda\), \((u_\lambda\cdot\nabla)u_\lambda\), \(\nabla p_\lambda\), and \(\nu\Delta u_\lambda\). Also, \(\nabla\cdot u_\lambda=\lambda^2(\nabla\cdot u)(y,s)=0\). Thus a solution for a prescribed force \(f\) maps to a solution for \(f_\lambda\). It solves the same prescribed-force problem when \(f_\lambda=f\), as in the unforced case.

**Energy, \(L^3\), and units.** Let \(\Omega_\lambda=\lambda^{-1}\Omega\), and define kinetic energy per unit density by \(E(t)=\tfrac12\int_\Omega |u(x,t)|^2\,dx\). Since \(dx=\lambda^{-3}dy\),
\[
E_\lambda(t)=\lambda^{-1}E(\lambda^2t),\qquad
\|u_\lambda(t)\|_{L^3(\Omega_\lambda)}
=\|u(\lambda^2t)\|_{L^3(\Omega)}.
\]
In length, time, and mass units \(L,T,M\), the fields have units \([u]=L/T\), \([p]=L^2/T^2\), \([\nu]=L^2/T\), and \([f]=L/T^2\). The integrated energy \(E\) has units \(L^5/T^2\). Multiplication by the constant density \(\rho\) gives physical kinetic energy with units \(ML^2/T^2\) and the same factor \(\lambda^{-1}\). The spatial \(L^3\) norm has units \(L^2/T\), so \(\|u\|_3/\nu\) is dimensionless.

**Energy estimates.** With sufficient decay or integrability on \(\mathbb R^3\), homogeneous no-slip walls, or periodic boundary conditions, the smooth energy balance is
\[
E(t)+\nu\int_0^t\|\nabla u(\tau)\|_2^2\,d\tau
=E(0)+\int_0^t\!\int_\Omega f\cdot u\,dx\,d\tau .
\]
Every term for the dilated solution equals \(\lambda^{-1}\) times its original counterpart evaluated through time \(\lambda^2t\). The balance therefore survives, as does the Leray–Hopf energy inequality with \(\leq\) in place of equality. The numerical energy bound changes. In particular, concentration at length scale \(1/\lambda\) for large \(\lambda\) decreases the energy while preserving the \(L^3\) norm. This is the sense in which the three-dimensional energy estimate is supercritical.

**Boundary conditions.**

- On \(\mathbb R^3\), the domain stays fixed. Decay at infinity and finite-energy membership are preserved.
- On a bounded domain \(\Omega\), zero velocity on \(\partial\Omega\) becomes zero velocity on \(\partial\Omega_\lambda\). The walls move under the dilation, so a fixed vessel generally loses the symmetry. In an estimate \(\|u\|_2\leq C_P\|\nabla u\|_2\), the optimal Poincaré constant becomes \(C_P/\lambda\).
- A periodic box of side \(\ell\) becomes one of side \(\ell/\lambda\). The integral scalings above apply over one corresponding cell. For a positive integer \(\lambda\), the dilated field can also be viewed on the original box by repeating the smaller cell \(\lambda^3\) times. Integrals over that fixed box must count all those copies.

**Regularity.** Smoothness, finite-energy weak-solution status, and regularity or singularity at corresponding spacetime points are preserved when the domain, force, and initial data are transformed together. A lifespan \(T_*\) becomes \(T_*/\lambda^2\), so global existence remains global and a finite singular time remains finite. Quantitative regularity hypotheses scale according to their norms. On corresponding time intervals \(I_\lambda=\lambda^{-2}I\),
\[
\|u_\lambda\|_{L^q(I_\lambda;L^r(\Omega_\lambda))}
=\lambda^{1-2/q-3/r}\|u\|_{L^q(I;L^r(\Omega))}.
\]
Thus the critical Serrin norms with \(2/q+3/r=1\), including the endpoint \(L^\infty_tL^3_x\), retain their values. Bounds in other norms acquire the displayed factor. Applying a regularity theorem still requires its hypotheses on the force and boundary. The scaling alone leaves global smoothness for arbitrary smooth finite-energy data in three dimensions open.
```

## C44976 (prompt P06, F3_stokes, scaffolded)

```text
At fixed \(\nu>0\), the linear Stokes equations admit an **independent amplitude rescaling**. For any dimensionless length-scale factor \(\lambda>0\) and dimensionless amplitude factor \(A>0\),
\[
u_{A,\lambda}(x,t)=A\,u(\lambda x,\lambda^2t),\qquad
p_{A,\lambda}(x,t)=A\lambda\,p(\lambda x,\lambda^2t).
\]
One may add an arbitrary function of time to the pressure. Here \(p\) is pressure divided by constant density, so \([p]=L^2T^{-2}\), while \([u]=LT^{-1}\) and \([\nu]=L^2T^{-1}\). The time derivative, pressure gradient, and viscous term all acquire the same factor \(A\lambda^2\).

For finite norms and constant mass density \(\rho\), a change of spatial variables gives

| Quantity | Transformation | Units |
|---|---|---|
| Kinetic energy \(E(t)=\frac{\rho}{2}\int_{\mathbb R^3}|u(x,t)|^2\,dx\) | \(E_{A,\lambda}(t)=A^2\lambda^{-3}E(\lambda^2t)\) | \(ML^2T^{-2}\) |
| Energy divided by density \(E(t)/\rho\) | Same factor \(A^2\lambda^{-3}\) | \(L^5T^{-2}\) |
| Spatial norm \(\|u(t)\|_{L^3(\mathbb R^3)}\) | \(\|u_{A,\lambda}(t)\|_3=A\lambda^{-1}\|u(\lambda^2t)\|_3\) | \(L^2T^{-1}\) |

For Navier–Stokes, the convection term \((u\cdot\nabla)u\) acquires the factor \(A^2\lambda\). Matching it to \(A\lambda^2\) selects **\(A=\lambda\)**. Under this shared dilation, pressure scales by \(\lambda^2\), energy by \(\lambda^{-1}\), and the spatial \(L^3\) norm is invariant at corresponding times. Thus \(L^3\) is **scale-critical** despite having physical units. Concentrating a profile by this dilation preserves its \(L^3\) norm while reducing its energy.

Scaling identifies which estimates can control all length scales on equal terms. It proves neither regularity nor blow-up. For divergence-free \(L^2\) data on \(\mathbb R^3\), the Stokes velocity is \(e^{\nu t\Delta}u_0\), which is smooth for every \(t>0\). Transferring that conclusion to three-dimensional Navier–Stokes would require control of nonlinear convection. The shared dilation supplies no such estimate, and global regularity for arbitrary smooth finite-energy Navier–Stokes data remains open.
```

## C97691 (prompt P04, F2_forced, scaffolded)

```text
Let \(\lambda>0\) be **dimensionless**, and set \(y=\lambda x\), \(s=\lambda^2t\). The viscosity stays fixed.

### Pressure and force

For \(u_\lambda(x,t)=\lambda u(y,s)\),
\[
\partial_tu_\lambda=\lambda^3\partial_su,\qquad
(u_\lambda\cdot\nabla_x)u_\lambda=\lambda^3(u\cdot\nabla_y)u,\qquad
\Delta_xu_\lambda=\lambda^3\Delta_yu.
\]
Thus the required transformations are
\[
\boxed{p_\lambda(x,t)=\lambda^2p(\lambda x,\lambda^2t)+c(t)},\qquad
\boxed{f_\lambda(x,t)=\lambda^3f(\lambda x,\lambda^2t)},
\]
where \(c(t)\) is an arbitrary pressure gauge. Also
\[
\nabla_x\cdot u_\lambda=\lambda^2\nabla_y\cdot u=0.
\]
The initial data become \(u_{\lambda,0}(x)=\lambda u_0(\lambda x)\). A prescribed force generally changes: this is a symmetry of the family of forced problems, and of the unforced problem.

The physical units are
\[
[u]=L/T,\qquad [p]=L^2/T^2,\qquad
[\nu]=L^2/T,\qquad [f]=L/T^2.
\]
The dilation changes amplitudes and characteristic length/time scales; it does not change these units.

### Energy and \(L^3\)

Write \(\Omega_\lambda=\lambda^{-1}\Omega\). Changing variables gives
\[
\|u_\lambda(t)\|_{L^q(\Omega_\lambda)}
=\lambda^{1-3/q}\|u(\lambda^2t)\|_{L^q(\Omega)}.
\]
Consequently, the integrated kinetic energy **per unit density** satisfies
\[
\boxed{\mathcal E_\lambda(t)=\lambda^{-1}\mathcal E(\lambda^2t)},
\qquad
\mathcal E(t)=\frac12\int_\Omega |u|^2\,dx.
\]
Its units are \(L^5/T^2\). The physical total energy is \(E=\rho\mathcal E\), with units \(ML^2/T^2\), and has the same scaling for fixed density \(\rho\). The pointwise specific kinetic energy \(|u|^2/2\), by contrast, scales as \(\lambda^2\).

Meanwhile,
\[
\boxed{\|u_\lambda(t)\|_{L^3(\Omega_\lambda)}
=\|u(\lambda^2t)\|_{L^3(\Omega)}},
\qquad [\|u\|_{L^3}]=L^2/T.
\]
“Invariant” here means unchanged at corresponding times, not dimensionless. For example, \(\|u\|_{L^3}/\nu\) is dimensionless.

### Energy estimates and boundaries

For sufficiently regular solutions, with suitable decay or integrability at infinity, stationary no-slip walls, or periodic boundaries,
\[
\mathcal E(t)+\nu\int_0^t\|\nabla u(s)\|_2^2\,ds
=\mathcal E(0)+\int_0^t\!\int_\Omega f\cdot u\,dx\,ds.
\]
For Leray–Hopf weak solutions, the corresponding energy inequality holds under the usual data and force assumptions.

**Every term in this integrated balance scales by \(\lambda^{-1}\)** when the original endpoint is \(\lambda^2t\). Thus the equality or inequality survives, but its numerical energy bound changes. In particular,
\[
\|\nabla u_\lambda(t)\|_2^2
=\lambda\|\nabla u(\lambda^2t)\|_2^2.
\]
The local energy inequality also survives for suitable weak solutions.

| Setting | What survives, and what changes |
|---|---|
| Whole space \(\mathbb R^3\) | The domain is unchanged. Finite-energy and usual integrability/decay classes are preserved, with scaled norms. No Poincaré spectral gap is created. |
| Bounded domain \(\Omega\), no-slip walls | No-slip survives on \(\partial\Omega_\lambda\). Generally this is a problem on a different domain, not a symmetry of the original fixed container. |
| Periodic box with side lengths \(L_i\) | Periodicity survives with side lengths \(L_i/\lambda\). Arbitrary dilations do not preserve a fixed box. Zero spatial mean, if imposed, is preserved. |

For no-slip domains, and for mean-zero periodic fields, the Poincaré constant in
\(\|u\|_2\le C_P\|\nabla u\|_2\) transforms as
\[
C_{P,\lambda}=C_P/\lambda.
\]
Hence the associated unforced energy-decay rate scales by \(\lambda^2\), consistently with the time dilation. A nonzero periodic mean prevents this estimate for the full velocity.

### Regularity

A solution on \(0\le t<T\) maps to one on \(0\le t<T/\lambda^2\). Smoothness, the corresponding weak/strong solution classes, and uniqueness within a specified class are preserved under this invertible transformation. A singularity at \((x_*,T)\), if one exists, maps to \((x_*/\lambda,T/\lambda^2)\). Global existence remains global.

Quantitative regularity bounds need not be invariant. In particular,
\[
\|u_\lambda\|_{L^a_tL^b_x(0,T/\lambda^2)}
=\lambda^{1-2/a-3/b}
\|u\|_{L^a_tL^b_x(0,T)}.
\]
Thus the critical Serrin norms, \(2/a+3/b=1\), are invariant, including \(L^\infty_tL^3_x\); the usual regularity theorems retain their required hypotheses on forcing and boundaries.

Energy is **not** a critical norm: increasing \(\lambda\) makes total energy arbitrarily small while preserving any putative singularity on the correspondingly shorter time scale. The energy inequality survives the dilation, but it does not thereby establish global regularity in three dimensions.
```
