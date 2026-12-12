module

public import AngularResidues.Fourier
public import AngularResidues.Measurements
public import Mathlib.Data.Fintype.BigOperators

/-! Top-level statements from the cyclic determinant sum, with no imported
geometric hypotheses. Geometry identifies this sum with a projected residue. -/
@[expose] public section
noncomputable section
namespace Angular

def root (q : ℕ) : ℂ := Complex.exp (2*Real.pi*Complex.I/q)

theorem reconstruction {q : ℕ} (ho : Odd q) (j : Fin q) :
    ∃ h > 0, twice^[h] j = j ∧
      -extract q (fun k => (channel q (root q) k).re) j =
       (∑ i ∈ Finset.range h, (1/2:ℝ)^i * lifted (root q) (twice^[i] j)) /
         (1 - (1/2:ℝ)^h) :=
  fourier_inverse (Complex.isPrimitiveRoot_exp q (ne_of_gt
    ((Nat.zero_le j.val).trans_lt j.isLt))) ho j

variable {ι : Type*} [Fintype ι]

/-- Observable at invariant character, with normalization W(0)/p. -/
def reading (s : ι → Weight) (w : ι → ℝ) (q : ℕ) : ℝ :=
  ∑ i, w i * ((channel q (root q) ((s i).residue q)).re / ((q:ℝ)^2-1))

theorem reading_eq (s : ι → Weight) (w : ι → ℝ) {q : ℕ} (hq : 0 < q) :
    reading s w q = measured s w q := by
  apply Finset.sum_congr rfl
  intro i _
  have hm : (s i).residue q < q := Nat.mod_lt _ hq
  have hr : IsPrimitiveRoot (root q) q := Complex.isPrimitiveRoot_exp q hq.ne'
  rw [channel_eq hr hm, Complex.ofReal_re, vertex]

/-- Three actual rotation readings detect the mass at |s| ≥ 1. -/
theorem three_order_test (s : ι → Weight) {w : ι → ℝ} (hw : ∀ i, 0 ≤ w i)
    {q r t : ℕ} (hq : 1 < q) (hqr : q < r) (hrt : r < t)
    (oq : Odd q) (orr : Odd r) (ot : Odd t) (hf : ∀ i, (s i).fits q)
    {δ : ℝ} (h₁ : reading s w q - reading s w r ≤ δ)
    (h₂ : reading s w t - reading s w r ≤ δ) :
    leakage s w * gap (coord q) (coord r) (coord t) ≤ δ := by
  rw [reading_eq s w (by omega : 0 < q), reading_eq s w (by omega : 0 < r)] at h₁
  rw [reading_eq s w (by omega : 0 < t), reading_eq s w (by omega : 0 < r)] at h₂
  exact measured_bound s hw hq hqr hrt oq orr ot hf h₁ h₂

/-- All three readings equal if and only if every positive weight is minimal. -/
theorem exact_test (s : ι → Weight) {w : ι → ℝ} (hw : ∀ i, 0 ≤ w i)
    {q r t : ℕ} (hq : 1 < q) (hqr : q < r) (hrt : r < t)
    (oq : Odd q) (orr : Odd r) (ot : Odd t) (hf : ∀ i, (s i).fits q) :
    (reading s w q = reading s w r ∧ reading s w t = reading s w r) ↔
      ∀ i, 0 < w i → (s i).n = 0 := by
  rw [reading_eq s w (by omega : 0 < q), reading_eq s w (by omega : 0 < r),
      reading_eq s w (by omega : 0 < t), measured_eq s w hq oq hf,
      measured_eq s w (hq.trans hqr) orr (fun i => (s i).fits_mono (hf i) hqr.le),
      measured_eq s w ((hq.trans hqr).trans hrt) ot
        (fun i => (s i).fits_mono (hf i) (hqr.trans hrt).le)]
  constructor
  · intro h
    have ha : (1:ℝ) < q := by exact_mod_cast hq
    have hb : (1:ℝ) < r := by exact_mod_cast (hq.trans hqr)
    exact three_order_rigidity s hw (coord_range ha).1
      (coord_increases ha (by exact_mod_cast hqr : (q : ℝ) < r))
      (coord_increases hb (by exact_mod_cast hrt : (r : ℝ) < t)) h.1 h.2
  · intro h
    have same (a b : ℝ) : readout s w a = readout s w b := by
      apply Finset.sum_congr rfl
      intro i _
      rcases (hw i).eq_or_lt with he | hp
      · simp [← he]
      · simp [Weight.response, Weight.tri, Weight.reciprocal, h i hp]
    exact ⟨same _ _, same _ _⟩

/-- For any two endpoints a single probability distribution, supported on 1
and 3/2, gives equal readings at both and attains the bound at every middle
order. It works simultaneously for every finite design with these endpoints. -/
theorem sharp_design {q t : ℕ} (hq : 1 < q) (hqt : q < t) (oq : Odd q) (ot : Odd t) :
    ∃ (s : Bool → Weight) (w : Bool → ℝ),
      (∀ i, (s i).fits q) ∧ (∀ i, 0 < w i) ∧ (∑ i, w i) = 1 ∧ leakage s w = 1 ∧
      reading s w q = reading s w t ∧
      ∀ r : ℕ, q < r → r < t → Odd r →
        reading s w q - reading s w r = gap (coord q) (coord r) (coord t) := by
  let a := coord q
  let c := coord t
  let s (i : Bool) : Weight := ⟨i,1⟩
  let w (i : Bool) : ℝ := if i then a*c else 1-a*c
  have ha := coord_range (by exact_mod_cast hq : (1:ℝ) < q)
  have hc := coord_range (by exact_mod_cast hq.trans hqt : (1:ℝ) < t)
  have hac : a < c := coord_increases (by exact_mod_cast hq) (by exact_mod_cast hqt)
  obtain ⟨h₀,h₁,h₂,h₃⟩ := witness_sharp ha.1 hac hc.2
  have hf (i : Bool) : (s i).fits q := by
    have hh := Nat.odd_iff.mp oq
    cases i <;> simp [Weight.fits, s] <;> omega
  have eq (r : ℕ) (hle : q ≤ r) (orr : Odd r) :
      reading s w r = witness a c (coord r) := by
    rw [reading_eq s w (by omega), measured_eq s w (by omega) orr
      (fun i => (s i).fits_mono (hf i) hle)]
    simp [readout, w, s, witness, add_comm]
  refine ⟨s,w,hf,?_,?_,?_,?_,?_⟩
  · intro i; cases i
    · exact h₀
    · exact h₁
  · simp [w]
  · simp [leakage, s, w, Weight.outside]
  · rw [eq q le_rfl oq, eq t hqt.le ot]; exact h₂
  · intro r hr _ orr
    rw [eq q le_rfl oq, eq r hr.le orr]
    exact h₃ (coord r) (coord_range (by exact_mod_cast hq.trans hr : (1:ℝ) < r)).1

end Angular
end
