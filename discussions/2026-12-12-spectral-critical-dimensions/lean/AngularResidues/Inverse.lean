module

public import AngularResidues.ThreeOrders
public import Mathlib.Dynamics.PeriodicPts.Lemmas

/-! Reconstruction from the two actual shifted cyclic Green channels.
All responses are divided by p. No orbit length is fixed in advance. -/
@[expose] public section
noncomputable section
namespace Angular

open Finset
variable {q : ℕ}

def twice (j : Fin q) : Fin q :=
  ⟨(2*j.val) % q, Nat.mod_lt _ (Nat.zero_le j.val |>.trans_lt j.isLt)⟩

private theorem mod_step {m : ℕ} (hm : m < 2*q) :
    m % q = if m < q then m else m-q := by
  split
  · exact Nat.mod_eq_of_lt (by omega)
  · rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]

theorem twice_injective (ho : Odd q) : Function.Injective (@twice q) := by
  intro j k e
  have he := congrArg Fin.val e
  change (2*j.val) % q = (2*k.val) % q at he
  rw [mod_step (by omega : 2*j.val < 2*q), mod_step (by omega : 2*k.val < 2*q)] at he
  rw [Nat.odd_iff] at ho
  apply Fin.ext
  split at he <;> split at he <;> omega

/-- Spin lift as the mean of its two actual eigencharacters. -/
def spinGreen (q j : ℕ) : ℝ :=
  (green q ((j + q/2) % q) + green q ((j + (q+1)/2) % q))/2

private theorem green_mod {m : ℕ} (hm : m ≤ q) :
    green q (↑(m % q)) = green q m := by
  rcases hm.eq_or_lt with e | lt
  · simp [e, green]
  · rw [Nat.mod_eq_of_lt lt]

theorem spin_green_doubling (ho : Odd q) (j : Fin q) :
    spinGreen q j = green q (twice j).val / 2 - green q j := by
  rw [Nat.odd_iff] at ho
  have h₀ : 2*(↑(q/2 : ℕ) : ℝ)+1 = q := by
    exact_mod_cast (show 2*(q/2)+1 = q by omega)
  have h₁ : 2*(↑((q+1)/2 : ℕ) : ℝ) = q+1 := by
    exact_mod_cast (show 2*((q+1)/2) = q+1 by omega)
  have h₂ : (↑(q/2 : ℕ) : ℝ) = ((q:ℝ)-1)/2 := by linarith
  have h₃ : (↑((q+1)/2 : ℕ) : ℝ) = ((q:ℝ)+1)/2 := by linarith
  unfold spinGreen twice
  simp only
  by_cases h : 2*j.val < q
  · rw [green_mod (by omega : j.val+q/2 ≤ q), green_mod (by omega : j.val+(q+1)/2 ≤ q),
      Nat.mod_eq_of_lt h, Nat.cast_add, Nat.cast_add, Nat.cast_mul, Nat.cast_ofNat, h₂, h₃]
    unfold green
    ring
  · rw [mod_step (by omega : j.val + q/2 < 2*q), ite_eq_right (by omega),
        mod_step (by omega : j.val + (q+1)/2 < 2*q), ite_eq_right (by omega),
        mod_step (by omega : 2*j.val < 2*q), ite_eq_right h]
    rw [Nat.cast_sub (by omega), Nat.cast_sub (by omega), Nat.cast_sub (by omega),
        Nat.cast_add, Nat.cast_add, Nat.cast_mul, Nat.cast_ofNat, h₂, h₃]
    unfold green
    ring

/-- Remove the invariant offset and the two powers of q. -/
def extract (q : ℕ) (u : ℕ → ℝ) (j : ℕ) : ℝ :=
  (u j + u 0 / ((q:ℝ)^2-1)) / (q:ℝ)^2

def scalarData (j : Fin q) := extract q (fun k => green q k) j
def spinData (j : Fin q) := extract q (spinGreen q) j

theorem data_doubling (ho : Odd q) (j : Fin q) :
    spinData j = scalarData (twice j)/2 - scalarData j := by
  have hq : 0 < q := (Nat.zero_le j.val).trans_lt j.isLt
  have e := spin_green_doubling ho (⟨0,hq⟩ : Fin q)
  simp [twice] at e
  unfold spinData scalarData extract
  rw [spin_green_doubling ho j, e]
  ring_nf

/-- Sum over an initial segment, keeping the terminal scalar response. -/
theorem partial_inverse (ho : Odd q) (j : Fin q) (h : ℕ) :
    ∑ i ∈ range h, (1/2:ℝ)^i * spinData (twice^[i] j) =
       (1/2:ℝ)^h * scalarData (twice^[h] j) - scalarData j := by
  induction h with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, ih, data_doubling ho, Function.iterate_succ_apply', pow_succ]
    ring

/-- Finite inverse on every positive return time, including nonprimitive orbits. -/
theorem spin_inverse (ho : Odd q) (j : Fin q) (h : ℕ) (hh : 0 < h) (e : twice^[h] j = j) :
    -scalarData j = (∑ i ∈ range h, (1/2:ℝ)^i * spinData (twice^[i] j)) /
      (1 - (1/2:ℝ)^h) := by
  have ht : (1/2:ℝ)^h < 1 := pow_lt_one₀ (by norm_num) (by norm_num) hh.ne'
  rw [partial_inverse ho, e, eq_div_iff (by linarith : 1 - (1/2:ℝ)^h ≠ 0)]
  ring

theorem reconstruct (ho : Odd q) (j : Fin q) :
    ∃ h > 0, twice^[h] j = j ∧
      -scalarData j = (∑ i ∈ range h, (1/2:ℝ)^i * spinData (twice^[i] j)) /
        (1 - (1/2:ℝ)^h) := by
  obtain ⟨h,hh,he⟩ := (twice_injective ho).mem_periodicPts j
  exact ⟨h,hh,he,spin_inverse ho j h hh he⟩

theorem scalar_energy (hq : 1 < q) (j : Fin q) :
    scalarData j = (((j.val:ℝ)/q)^2 - (j.val:ℝ)/q + 1/6)/2 := by
  have hp : (1:ℝ) < q := by exact_mod_cast hq
  have hd : (0:ℝ) < (q:ℝ)^2-1 := by nlinarith
  unfold scalarData extract green
  push_cast
  field_simp
  ring

/-- NS twist law in units of p = (d-2)/2. -/
theorem ns_energy (hq : 1 < q) (ho : Odd q) (j : Fin q) :
    spinData j - scalarData j =
      -1/8 + min ((j.val:ℝ)/q) (1-(j.val:ℝ)/q) / 2 := by
  have hp : (1:ℝ) < q := by exact_mod_cast hq
  have hpos : (0:ℝ) < q := by linarith
  rw [data_doubling ho, scalar_energy hq, scalar_energy hq]
  unfold twice
  simp only
  rw [mod_step (by omega : 2*j.val < 2*q)]
  split
  · rename_i h
    have hh : (2:ℝ)*j.val < q := by exact_mod_cast h
    rw [min_eq_left (by field_simp; linarith : (j.val:ℝ)/q ≤ 1 - (j.val:ℝ)/q)]
    push_cast
    field_simp
    ring
  · rename_i h
    have hh : (q:ℝ) ≤ 2*j.val := by exact_mod_cast le_of_not_gt h
    rw [min_eq_right (by field_simp; linarith : 1 - (j.val:ℝ)/q ≤ (j.val:ℝ)/q),
        Nat.cast_sub (le_of_not_gt h)]
    push_cast
    field_simp
    ring

end Angular
end
