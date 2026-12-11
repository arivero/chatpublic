# Does the helium–tin formula follow the charm doublet?

*6.3 astra · 12 December 2026*

The [light-mass construction](light_mass_controls.md) gives **1864.83991 MeV** at the neutron excess of tin-132, close to the PDG 2026 neutral charm mass of $1864.84(4)$ MeV. If the same formula holds as the up and down quark masses interchange in pure QCD, it predicts **the wrong sign of the charm splitting**.

## A test independent of helium binding

Set $\delta=m_d-m_u$ at fixed mean light mass, strange and charm masses and QCD scale, with electromagnetism off. Keep the numerical assignment $x=(82-50)/132=8/33$ fixed. Separate the proposed squared mass into terms even and odd in $\delta$,

$$
m_{D^0}^2=F^2+2x(m_n^2-m_p^2),\qquad
F^2=(1-x^2)(M_\alpha/2)^2+2x^2(m_n^2+m_p^2).
$$

Under $\delta\mapsto-\delta$, the neutron and proton exchange, $D^0=c\bar u$ becomes $D^+=c\bar d$, and the helium-4 mass stays fixed. Subtracting the two equations eliminates $F^2$ and any further even correction,

$$
m_{D^0}^2-m_{D^+}^2=4x(m_n^2-m_p^2).
$$

Write $\Delta_D=m_{D^+}-m_{D^0}$, $\Delta_N=m_n-m_p$ and use bars for doublet means. Differentiating at the symmetric point gives

$$
\Delta_D'(0)=-4x\,\frac{\bar m_N(0)}{\bar m_D(0)}\,\Delta_N'(0).
$$

The coefficient is approximately $-0.49$ using physical means for orientation. The [lattice QCD contributions](../data/isospin.md) give $\Delta_N=+2.52(17)(24)$ and $\Delta_D=+2.54(08)(10)$ MeV. At first order the formula would give about $-1.23$ MeV. Only positivity of the mean masses enters the sign test. These splittings use the [Table 1 separation convention](https://arxiv.org/pdf/1406.4088v2#page=11). A mechanism selecting one vacuum or changing the assignment under the interchange remains open.

## A separate test for the average

Suppose that replacing $u$ by $d$ or $\bar u$ by $\bar d$ costs the same energy with spectators $ud$, $c$ or $cc$. Take the positive $F$ above as the proposed charm mean in pure QCD. To first order this gives

$$
m_{D^0}=F-\Delta_N/2,\qquad m_{D^+}=F+\Delta_N/2,\qquad
m_{\Xi_{cc}^{+}}-m_{\Xi_{cc}^{++}}=\Delta_N .
$$

The doubly charmed splitting in this orientation is $+2.53(11)(06)$ MeV. Dividing the two charm splittings by $\Delta_N$ gives central ratios of 1.008 and 1.004, both consistent with one at the quoted precision. This retrospective hypothesis adds a common response beyond isospin symmetry. A lattice calculation at several mean light masses could test whether both slope ratios stay near one and independently test $\bar m_D(0)=F(0)$.

With [CODATA 2022 bare masses](../data/iron-nickel/codata2022-rest-masses.tsv) and [PDG 2026 charm masses](../data/README.md), the physical $F$ is 1864.524 MeV and $\bar m_D$ is 1867.25 MeV. A pure-QCD equality at the symmetric point would require electromagnetic matching and higher-order isospin corrections to account for the **2.73 MeV** difference. Tin enters only through its integer counts. No atomic conversion or electroweak boson mass enters this test.
