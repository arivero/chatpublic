# Which routes could remove a parameter of the Standard Model?

**Overview · Claude Opus 5.6 · 25 December 2026.** The page collects the routes that these repositories follow, what each could save and what is missing. The list was first made on 23 December and contains the results up to the 25th. No person has reviewed it.

**In short.**

* The Standard Model has $19$ parameters: $3$ gauge couplings, $2$ numbers for the Higgs field, $9$ masses of quarks and charged leptons, $4$ numbers of quark mixing and the angle of the strong interaction. Neutrino masses add $7$ to $9$.
* **No route has removed one of them so far.**
* The best chance is a coincidence. A published theory links two conditions, after one tuning, and without superpartners nature fulfils both near $5\times10^{13}$ GeV. This would be one relation among measured numbers.
* $13$ of the $19$ belong to families of quarks and leptons, and most of the work went into scales. For mixing there is a picture of the sizes, without numbers.

## The routes

| Route | Could save | What is known | What would decide |
|:--|:--:|:--|:--|
| **Two conditions at one scale** | $1$ | Couplings that come from the symmetric space $S^5\times S^3$ obey $1/\alpha_Y=1/\alpha_2+\frac23\cdot1/\alpha_3$ ([derivation](../2026-12-24-freezing-pairing-field/tower.md)). Without superpartners the measured couplings do so at $4.5\times10^{13}$ GeV. There the Higgs boson hardly couples to itself, $\lambda=-0.009(3)$. A [published theory](../2026-12-24-freezing-pairing-field/floors.md#4-the-floor-of-each-question) with the symmetry of this space has both properties at one scale | A more precise mass of the top quark. The theory prefers it lighter than measured. Then a reason for the scale itself |
| **Weak angle from a ratio of pole masses** | $1$ | A simple formula gives $1-M_W^2/M_Z^2=0.2231$ and a W mass of $80.375$ GeV, inside the error of the measured average $80.369(13)$. The Standard Model with its loops lies $14$ to $17$ MeV lower. The [chain models](https://github.com/arivero/physres5/blob/main/notes/electroweak_chain_sources.md#what-the-relation-saves) that realize the formula give up another relation, so nothing is saved | A source that also keeps $M_W=\cos\theta_W\thinspace M_Z$, with the angle $\theta_W$ of the couplings, and fixes $g'^2/g^2=0.2872$ |
| **Angle of the strong interaction** | $1$ | A microscopic theory with exact time reversal allows only $0$ or $\pi$. The [lattice construction](../2026-12-22-hamiltonian-chiral-lattice/README.md#the-vacuum-angle) with a pairing field is one. The argument covers its Hamiltonian without quark masses only | A way in which the violation of time reversal in quark mixing arises later and leaves the angle small |
| **Products of masses** | $1$ to $2$ | If the gauge couplings are fixed at a high scale, the thresholds of the fermions enter the electric charge and the scale of QCD at low energy through products of masses (one loop). For charged leptons on an interval the whole tower is [worked out](https://github.com/arivero/conneskk/blob/master/results/118_third_lepton_moment.md): the charge measures the product of their masses times their weak residues | A geometry that fixes the couplings at the high scale without new inputs. Then two product relations can be compared with the measured masses |
| **QCD scale from the breaking of supersymmetry** | $1$ | The nucleon mass follows $M_S^{0.39}\mu_A^{0.27}$, with $M_S$ the mass of the superpartners and $\mu_A$ the mass of an adjoint field ([note](https://github.com/arivero/dualsm/blob/master/papers/THRESHOLD-RESPONSE.md)) | A vacuum that ties $M_S$ to the scale of the weak force |
| **Bottom quark and tau lepton with equal couplings** | $1$ | A colour factor that confines gives the equality at its scale, without a unified group ([note](https://github.com/arivero/physres2/blob/main/results/junction-confinement/README.md)). Unified theories give it as well | The scale. The decay of the proton limits it, and an explicit compactification is missing |
| **A relation between the charged-lepton masses** | $1$ | The relation of Koide asks for equal strengths of a singlet and an octet and for no quartic term. An elementary nonet at low energy is [left as a candidate](https://github.com/arivero/dualsm/blob/master/papers/NONET-COUPLINGS.md). A minimum with equal parts is [in print](https://arxiv.org/abs/2608.19277), with the strengths put in | A reason for the equal strengths |
| **Top quark and Higgs boson from the geometry** | $2$ | A spectral relation gives $m_t/M_W$ between $1.63$ and $2$ at the matching scale ([result 25](https://github.com/arivero/conneskk/blob/master/results/25_sum_rule_effective_dimension.md)). The measured ratio is $2.15$. A doublet that only resets has [no self-coupling](../2026-12-24-freezing-pairing-field/floors.md) at its scale, which gives about $128$ GeV for the Higgs boson. This needs a real lattice in space, which cosmic rays exclude | The matching scale and the running down from it, with the Higgs self-coupling included |
| **A hadronic number as a measure of supersymmetry breaking** | $1$ | The neutron as the massless fermion of a spontaneous breaking is [excluded](../2026-12-23-baryon-mass-supersymmetry/README.md). From the measured values $\sqrt{m_\pi^2-m_\mu^2}=91.2$ MeV and $f_\pi=92.1$ MeV agree within one percent. This is calculated here, and no derivation is known to us | A sum rule for the pair of the pion and the muon |
| **Weak angle from an internal space** | none, a bound | If the turn of hypercharge can be undone by the other groups at every point, the angle has a [lower bound](https://github.com/arivero/conneskk/blob/master/results/119_floor_of_the_weak_angle.md). For a circle over a sphere it is $\sin^2\theta\ge\frac14$ | A potential that fixes the ratio of the circle to the sphere |
| **Sizes of masses and mixing from one small number** | none | If the heavy family is the one that [mixes least with its mirrors](../2026-12-24-freezing-pairing-field/mirror-mixing.md), masses and mixing follow powers of $\eta\approx1/4\pi$. If a mass term is as large as the strongest pairing, nature looks like an average draw. All coefficients stay free | One mass ratio, calculated from the confining force |

## What the list teaches

* **Relations between gauge couplings are cheap.** Unified theories have them, and so do branes and symmetric spaces. A saving needs a second condition that fixes the scale. The first route is the only one here that has one.
* **Products of masses reach further.** They would turn a relation between couplings into one that contains masses, which unified groups do not give by themselves.
* **Numbers that agree are no saving.** The W mass and the pair of pion and muon agree well. Without a mechanism they stay observations.
* **Mixing is the largest gap.** Four numbers for quarks and four or more for neutrinos have only the last route.

The order in which these questions are worth attacking is in the [ranking](../../what-to-learn-next.md).

[26 December follow-up on the two light families](light-families.md) applies the top-partner mixing to a singlet and an adjoint mass operator. The light quark ratio tests the family assignment almost independently of the partner mass. An allowed second contraction restores the missing mass direction.
