module

public import AngularResidues.ThreeOrders
public import Mathlib.Algebra.Order.BigOperators.Ring.Finset

/-! Connect the finite order lift, including reduction modulo q, to the real
interpolation theorem. The measured quantity is W(0)/p (no dimension factor). -/

@[expose] public section
namespace Angular
noncomputable section
open Finset

/-- Absolute weight n or n+1/2, in the order-q lift for q odd. -/
def Weight.residue (s : Weight) (q : ℕ) : ℕ :=
  (if s.half then (q+1)/2 + s.n else s.n) % q

def Weight.fits (s : Weight) (q : ℕ) : Prop :=
  if s.half then 2*s.n + 1 ≤ q else s.n ≤ q

def measured {ι : Type*} [Fintype ι] (s : ι → Weight) (w : ι → ℝ) (q : ℕ) : ℝ :=
  ∑ i, w i * vertex q ((s i).residue q)

theorem Weight.unfold_vertex (s : Weight) {q : ℕ} (hodd : Odd q) (hfit : s.fits q) :
    vertex q (s.residue q) = vertex q (s.index q) := by
  rw [Nat.odd_iff] at hodd
  let m := if s.half then (q+1)/2 + s.n else s.n
  have hm : m ≤ q := by
    unfold m
    unfold fits at hfit
    split <;> split at hfit <;> omega
  have hv : (m : ℝ) = s.index q := by
    unfold m index
    split
    · have h : 2 * ((q + 1) / 2) = q + 1 := by omega
      have hr : 2 * (↑((q + 1) / 2 : ℕ) : ℝ) = q + 1 := by exact_mod_cast h
      rw [Nat.cast_add]
      linarith
    · rfl
  change vertex q (↑(m % q)) = _
  rw [← hv]
  rcases hm.eq_or_lt with e | lt
  · rw [e, Nat.mod_self, Nat.cast_zero]
    simp [vertex, green]
  · rw [Nat.mod_eq_of_lt lt]

variable {ι : Type*} [Fintype ι]

theorem measured_eq (s : ι → Weight) (w : ι → ℝ) {q : ℕ}
    (hq : 1 < q) (hodd : Odd q) (hf : ∀ i, (s i).fits q) :
    measured s w q = readout s w (coord q) := by
  rw [readout_vertex s w (by exact_mod_cast hq : (1:ℝ) < q)]
  exact sum_congr rfl fun i _ => congrArg (w i * ·) ((s i).unfold_vertex hodd (hf i))

theorem Weight.fits_mono (s : Weight) {q r : ℕ} (hf : s.fits q) (hle : q ≤ r) :
    s.fits r := by
  unfold fits at *
  split <;> split at hf <;> omega

/-- A bound for the actual three readings, using the cutoff at the smallest order.
No a priori normalization of w is necessary. -/
theorem measured_bound (s : ι → Weight) {w : ι → ℝ} (hw : ∀ i, 0 ≤ w i)
    {q r t : ℕ} (hq : 1 < q) (hqr : q < r) (hrt : r < t)
    (oq : Odd q) (orr : Odd r) (ot : Odd t) (hf : ∀ i, (s i).fits q)
    {δ : ℝ} (h₁ : measured s w q - measured s w r ≤ δ)
    (h₂ : measured s w t - measured s w r ≤ δ) :
    leakage s w * gap (coord q) (coord r) (coord t) ≤ δ := by
  have qr := hq.trans hqr
  have ha : (1:ℝ) < q := by exact_mod_cast hq
  have hb : (1:ℝ) < r := by exact_mod_cast qr
  have er := measured_eq s w qr orr (fun i => (s i).fits_mono (hf i) hqr.le)
  rw [measured_eq s w hq oq hf, er] at h₁
  rw [measured_eq s w (qr.trans hrt) ot
    (fun i => (s i).fits_mono (hf i) (hqr.trans hrt).le), er] at h₂
  have h := three_order_bound s hw (coord_range ha).1
    (coord_increases ha (by exact_mod_cast hqr : (q : ℝ) < r))
    (coord_increases hb (by exact_mod_cast hrt : (r : ℝ) < t)) h₁ h₂
  exact h.1.trans h.2

/-- For a fixed finite set of orders, arbitrarily high integer weights can
have exactly the scalar eigenvalue at every order, even with positive mass. -/
theorem finite_alias (orders : Finset ℕ) (ho : ∀ q ∈ orders, 0 < q) (B : ℕ) :
    ∃ n > B, ∀ q ∈ orders, (Weight.mk false n).residue q = 0 := by
  let P := ∏ q ∈ orders, q
  have hP : 0 < P := prod_pos ho
  refine ⟨(B+1)*P, ?_, ?_⟩
  · exact lt_of_lt_of_le (Nat.lt_succ_self B) (Nat.le_mul_of_pos_right (B+1) hP)
  · intro q hq
    have d : q ∣ P := dvd_prod_of_mem id hq
    exact Nat.mod_eq_zero_of_dvd (dvd_mul_of_dvd_right d (B+1))


/-- Sharp normalized interval for every lift eigenvalue, without a spin cutoff. -/
theorem vertex_bounds {q m : ℕ} (hq : 1 < q) (ho : Odd q) (hm : m < q) :
    -(1/24:ℝ) ≤ vertex q m ∧ vertex q m ≤ 1/12 := by
  have hh : (1:ℝ) < q := by exact_mod_cast hq
  have hd : 0 < (q:ℝ)^2 - 1 := by nlinarith
  have hm' : (m:ℝ) < q := by exact_mod_cast hm
  have hn : (0:ℝ) ≤ m := by positivity
  have hs : (1:ℝ) ≤ ((q:ℝ)-2*m)^2 := by
    rw [Nat.odd_iff] at ho
    rcases (show 2*m+1 ≤ q ∨ q+1 ≤ 2*m by omega) with h | h
    · have h' : (2:ℝ)*m+1 ≤ q := by exact_mod_cast h
      nlinarith [sq_nonneg ((q:ℝ)-2*m-1)]
    · have h' : (q:ℝ)+1 ≤ 2*m := by exact_mod_cast h
      nlinarith [sq_nonneg ((q:ℝ)-2*m+1)]
  unfold vertex green
  rw [le_div_iff₀ hd, div_le_iff₀ hd]
  constructor
  · nlinarith
  · nlinarith

theorem measured_bounds {ι : Type*} [Fintype ι] (s : ι → Weight)
    {w : ι → ℝ} (hw : ∀ i, 0 ≤ w i) (hw₁ : ∑ i, w i = 1)
    {q : ℕ} (hq : 1 < q) (ho : Odd q) :
    -(1/24:ℝ) ≤ measured s w q ∧ measured s w q ≤ 1/12 := by
  have he (i : ι) := vertex_bounds hq ho
    (show (s i).residue q < q from Nat.mod_lt _ (by omega))
  constructor
  · calc
      _ = ∑ i, w i * -(1/24:ℝ) := by rw [← sum_mul, hw₁, one_mul]
      _ ≤ _ := sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (he i).1 (hw i)
  · calc
      _ ≤ ∑ i, w i * (1/12:ℝ) := sum_le_sum fun i _ =>
        mul_le_mul_of_nonneg_left (he i).2 (hw i)
      _ = _ := by rw [← sum_mul, hw₁, one_mul]

/-- With p = (d-2)/2, the signed tests are 2p*u and 2p*(u-v). -/
theorem critical_bounds {d u v : ℝ} (hd : 2 < d)
    (hu : -(1/24:ℝ) ≤ u) (hv : v ≤ 1/12) :
    ((d-2)*u = -1 → 26 ≤ d) ∧ ((d-2)*(u-v) = -1 → 10 ≤ d) := by
  constructor
  · intro h
    nlinarith [mul_le_mul_of_nonneg_left hu (sub_nonneg.mpr hd.le)]
  · intro h
    nlinarith [mul_le_mul_of_nonneg_left (sub_le_sub hu hv) (sub_nonneg.mpr hd.le)]

end
end Angular

namespace Angular

/-- Arithmetic of the first-level test, conditional on the specified energy law. -/
theorem first_level (d : ℝ) :
    (1 - (d-2)/24 = 0 ↔ d = 26) ∧ ((1:ℝ)/2 - (d-2)/16 = 0 ↔ d = 10) := by
  constructor <;> constructor <;> intro h <;> linarith

/-- Equality of lowest projected NS and chiral R multiplicities for N = 2m. -/
theorem ground_pairing (m : ℕ) (hm : 0 < m) :
    2*m = 2^(m-1) ↔ m = 4 := by
  have above (k : ℕ) : 2*(k+5) < 2^(k+4) := by
    induction k with
    | zero => decide
    | succ k ih =>
      rw [show k.succ + 4 = k + 4 + 1 by omega, pow_succ]
      omega
  by_cases h : 5 ≤ m
  · have hh := above (m-5)
    rw [show m-5+5 = m by omega, show m-5+4 = m-1 by omega] at hh
    omega
  · have he : m = 1 ∨ m = 2 ∨ m = 3 ∨ m = 4 := by omega
    rcases he with rfl | rfl | rfl | rfl <;> decide

end Angular
