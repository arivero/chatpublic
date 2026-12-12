module

public import Mathlib.Tactic.LinearCombination
public import Mathlib.Basic.Real.Basic
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Ring
public import Mathlib.Tactic.Positivity

/-!
Sharp three-order test for the normalized invariant response R = W(0)/p.
The input is the scalar Green polynomial at each lift eigenvalue. Absolute
weights are encoded by n (integer sector) or n + 1/2 (half-integer sector).
All mixtures below have arbitrary finite support and real coefficients.
-/

@[expose] public section
namespace Angular
noncomputable section
open Finset

/-- Scalar cyclic Green polynomial, before division by q² - 1. -/
def green (q m : ℝ) : ℝ := (q^2 - 1)/12 - m*(q-m)/2

def vertex (q m : ℝ) : ℝ := green q m / (q^2 - 1)
def coord (q : ℝ) : ℝ := (q-1)/(q+1)

theorem coord_range {q : ℝ} (hq : 1 < q) : 0 < coord q ∧ coord q < 1 := by
  unfold coord
  have hp : 0 < q + 1 := by linarith
  exact ⟨div_pos (by linarith) hp, (div_lt_one hp).2 (by linarith)⟩

theorem coord_increases {q r : ℝ} (hq : 1 < q) (hr : q < r) : coord q < coord r := by
  rw [coord, coord, div_lt_div_iff₀ (by linarith) (by linarith)]
  nlinarith

structure Weight where
  half : Bool
  n : ℕ

namespace Weight

/-- A representative up to m ↔ q - m, valid when the weight fits. -/
def index (s : Weight) (q : ℝ) : ℝ :=
  if s.half then q/2 + s.n + 1/2 else s.n


def tri (s : Weight) : ℝ := (s.n : ℝ) * (s.n + 1 : ℝ) / 2

def reciprocal (s : Weight) : ℝ :=
  if s.half then s.tri else (s.n : ℝ) * ((s.n : ℝ) - 1) / 2

def constant (s : Weight) : ℝ :=
  if s.half then -1/24 - s.tri/2 else 1/12 - (s.n : ℝ)^2/4

/-- The non-aliased response in the variable x = (q-1)/(q+1). -/
def response (s : Weight) (x : ℝ) : ℝ :=
  s.constant + (s.tri*x + s.reciprocal/x)/4

theorem vertex_eq (s : Weight) {q : ℝ} (hq : 1 < q) :
    vertex q (s.index q) = s.response (coord q) := by
  have h₁ : 0 < q - 1 := by linarith
  have h₂ : 0 < q + 1 := by linarith
  have h₃ : 0 < q^2 - 1 := by nlinarith
  cases s with
  | mk half n =>
    cases half <;>
      simp only [vertex, green, index, response, constant, reciprocal, tri, coord,
        Bool.false_eq_true, ite_false, ite_true] <;> field_simp <;> ring

def outside (s : Weight) : ℝ := if s.n = 0 then 0 else 1

theorem outside_le (s : Weight) : s.outside ≤ s.tri := by
  unfold outside tri
  split
  · positivity
  · have hn : (1 : ℝ) ≤ s.n := by exact_mod_cast (show 1 ≤ s.n by omega)
    nlinarith

end Weight

variable {ι : Type*} [Fintype ι]

def readout (s : ι → Weight) (w : ι → ℝ) (x : ℝ) : ℝ :=
  ∑ i, w i * (s i).response x

def moment (s : ι → Weight) (w : ι → ℝ) : ℝ := ∑ i, w i * (s i).tri
def leakage (s : ι → Weight) (w : ι → ℝ) : ℝ := ∑ i, w i * (s i).outside

theorem readout_vertex (s : ι → Weight) (w : ι → ℝ) {q : ℝ} (hq : 1 < q) :
    readout s w (coord q) = ∑ i, w i * vertex q ((s i).index q) := by
  simp only [readout, Weight.vertex_eq _ hq]

theorem leakage_le_moment (s : ι → Weight) {w : ι → ℝ} (hw : ∀ i, 0 ≤ w i) :
    leakage s w ≤ moment s w :=
  sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (s i).outside_le (hw i)

theorem three_order_identity (s : ι → Weight) (w : ι → ℝ)
    {a b c : ℝ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) :
    (c-b)*a*(readout s w a - readout s w b) +
    (b-a)*c*(readout s w c - readout s w b) =
    (b-a)*(c-b)*(c-a)/4 * moment s w := by
  simp only [readout, moment, ← sum_sub_distrib, mul_sum, ← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  unfold Weight.response
  field_simp
  ring

/-- Reciprocal condition number. The gap vanishes if two sample points coincide. -/
def gap (a b c : ℝ) : ℝ := (b-a)*(c-b)/(4*b)

theorem gap_pos {a b c : ℝ} (ha : 0 < a) (hab : a < b) (hbc : b < c) :
    0 < gap a b c :=
  div_pos (mul_pos (sub_pos.mpr hab) (sub_pos.mpr hbc)) (by linarith)

/-- Two one-sided errors suffice. In particular δ may be the oscillation. -/
theorem three_order_bound (s : ι → Weight) {w : ι → ℝ} (hw : ∀ i, 0 ≤ w i)
    {a b c δ : ℝ} (ha : 0 < a) (hab : a < b) (hbc : b < c)
    (h₁ : readout s w a - readout s w b ≤ δ)
    (h₂ : readout s w c - readout s w b ≤ δ) :
    leakage s w * gap a b c ≤ moment s w * gap a b c ∧
    moment s w * gap a b c ≤ δ := by
  have hb := ha.trans hab
  have hc := hb.trans hbc
  refine ⟨mul_le_mul_of_nonneg_right (leakage_le_moment s hw) (gap_pos ha hab hbc).le, ?_⟩
  have e₁ := mul_le_mul_of_nonneg_left h₁ (mul_nonneg (sub_nonneg.mpr hbc.le) ha.le)
  have e₂ := mul_le_mul_of_nonneg_left h₂ (mul_nonneg (sub_nonneg.mpr hab.le) hc.le)
  have h := add_le_add e₁ e₂
  rw [three_order_identity s w ha hb hc] at h
  apply le_of_mul_le_mul_left _ (mul_pos (sub_pos.mpr (hab.trans hbc)) hb)
  calc
    _ = (b-a)*(c-b)*(c-a)/4 * moment s w := by unfold gap; field_simp
    _ ≤ _ := h
    _ = _ := by ring

/-- Only absolute weights 0 and 1/2 can survive exact equality. -/
theorem three_order_rigidity (s : ι → Weight) {w : ι → ℝ} (hw : ∀ i, 0 ≤ w i)
    {a b c : ℝ} (ha : 0 < a) (hab : a < b) (hbc : b < c)
    (h₁ : readout s w a = readout s w b) (h₂ : readout s w c = readout s w b) :
    ∀ i, 0 < w i → (s i).n = 0 := by
  have h := three_order_bound s hw ha hab hbc (sub_nonpos.mpr h₁.le) (sub_nonpos.mpr h₂.le)
  have hle : leakage s w ≤ 0 := by
    apply le_of_mul_le_mul_right _ (gap_pos ha hab hbc)
    rw [zero_mul]
    exact h.1.trans h.2
  intro i hi
  by_contra hn
  have hpos : 0 < w i * (s i).outside := by simp [Weight.outside, hn, hi]
  have hnon : ∀ j ∈ (univ : Finset ι), 0 ≤ w j * (s j).outside := by
    intro j _
    apply mul_nonneg (hw j)
    unfold Weight.outside
    split <;> norm_num
  exact (not_lt.mpr hle) (hpos.trans_le (single_le_sum hnon (mem_univ i)))

/-- All the mass is at absolute weights 1 and 3/2. -/
def witness (a c x : ℝ) : ℝ :=
  (1-a*c) * (Weight.mk false 1).response x + (a*c) * (Weight.mk true 1).response x

theorem witness_sharp {a c : ℝ} (ha : 0 < a) (hac : a < c) (hc : c < 1) :
    0 < 1-a*c ∧ 0 < a*c ∧
    witness a c a = witness a c c ∧
    ∀ b : ℝ, 0 < b → witness a c a - witness a c b = gap a b c := by
  have hc₀ := ha.trans hac
  have hu : a*c < 1 := by nlinarith
  refine ⟨by linarith, mul_pos ha hc₀, ?_, ?_⟩
  · norm_num [witness, Weight.response, Weight.constant, Weight.reciprocal, Weight.tri]
    field_simp
    ring
  · intro b hb
    norm_num [witness, Weight.response, Weight.constant, Weight.reciprocal, Weight.tri, gap]
    field_simp
    ring

/-- Optimizing the intermediate measurement puts it at the geometric mean. -/
theorem optimal_middle {a b c t : ℝ} (hb : 0 < b) (ht : 0 < t) (h : t^2 = a*c) :
    gap a t c - gap a b c = (t-b)^2 / (4*b) := by
  unfold gap
  field_simp
  linear_combination (b-t) * h

end
end Angular
