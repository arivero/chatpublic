module

public import Mathlib.RingTheory.RootsOfUnity.Complex
public import AngularResidues.Inverse

/-! The finite Fourier sum on a normal two-plane. The identity term is
removed, matching the subtraction of the full trace in the manuscript. -/
@[expose] public section
noncomputable section
namespace Angular
open Finset
variable {q : ℕ}

/-- The defining normal-plane determinant, with the identity removed. -/
def kernel (z : ℂ) : ℂ := if z = 1 then 0 else (2-z-z⁻¹)⁻¹

def fourier (q : ℕ) (z : ℂ) : ℂ :=
  ∑ j ∈ range q, (green q j : ℂ) * z^j

theorem green_zero_mean (q : ℕ) : ∑ i ∈ range q, green q (i:ℝ) = 0 := by
  let G (j : ℕ) : ℝ := (j:ℝ)*((q:ℝ)^2-1)/12 -
    q*(j:ℝ)*(j-1)/4 + (j:ℝ)*(j-1)*(2*j-1)/12
  calc
    _ = ∑ i ∈ range q, (G (i+1) - G i) := by
      apply sum_congr rfl
      intro i _
      unfold G green
      push_cast
      ring
    _ = 0 := by rw [sum_range_sub]; unfold G; push_cast; ring

/-- A polynomial antidifference computes a complete Fourier mode. -/
theorem fourier_eq {z : ℂ} (hz : z^q = 1) (hne : z ≠ 0) :
    fourier q z = q * kernel z := by
  by_cases h : z = 1
  · subst z
    simp [fourier, kernel, ← Complex.ofReal_sum, green_zero_mean]
  let F (i : ℕ) : ℂ := z^i *
    ((z-1)^2 * (green q i : ℂ) - z*(z-1)*((i:ℂ)-((q:ℂ)-1)/2) + z^2)
  have he : (z-1)^3 * fourier q z = -(q:ℂ)*z*(z-1) := by
    calc
      _ = ∑ i ∈ range q, (F (i+1) - F i) := by
        unfold fourier
        rw [mul_sum]
        apply sum_congr rfl
        intro i _
        unfold F green
        rw [pow_succ]
        push_cast
        ring
      _ = _ := by
        rw [sum_range_sub]
        unfold F green
        rw [hz, pow_zero]
        push_cast
        ring
  have hn := sub_ne_zero.mpr h
  have hdet : 2-z-z⁻¹ ≠ 0 := by
    intro heq
    have hh : (z-1)^2 = 0 := by
      have hh' : (z-1)^2 = -z*(2-z-z⁻¹) := by field_simp; ring
      rw [hh', heq, mul_zero]
    exact (pow_ne_zero 2 hn) hh
  rw [kernel, ite_eq_right h]
  apply mul_left_cancel₀ (pow_ne_zero 3 hn)
  rw [he]
  apply mul_right_cancel₀ hdet
  rw [mul_assoc ((z-1)^3), mul_assoc (q:ℂ), inv_mul_cancel₀ hdet, mul_one]
  field_simp
  ring

theorem orthogonal {ζ : ℂ} (hz : IsPrimitiveRoot ζ q) {i j : ℕ}
    (hi : i < q) (hj : j < q) :
    ∑ k ∈ range q, (ζ^i / ζ^j)^k = if i = j then (q:ℂ) else 0 := by
  have hn := pow_ne_zero j (hz.ne_zero (by omega))
  split
  · subst i; simp [div_self hn]
  · rename_i hne
    have h : ζ^i / ζ^j ≠ 1 :=
      fun h₁ => hne (hz.pow_inj hi hj ((div_eq_one_iff_eq hn).mp h₁))
    rw [geom_sum_eq h, div_pow, ← pow_mul, ← pow_mul, pow_mul', pow_mul' ζ j q,
        hz.pow_eq_one]
    simp

def channel (q : ℕ) (ζ : ℂ) (j : ℕ) : ℂ :=
  ∑ k ∈ range q, kernel (ζ^k) * ((ζ^k)^j)⁻¹

theorem channel_eq {ζ : ℂ} (hz : IsPrimitiveRoot ζ q) {j : ℕ} (hj : j < q) :
    channel q ζ j = (green q j : ℂ) := by
  have hq : q ≠ 0 := by omega
  apply mul_left_cancel₀ (show (q:ℂ) ≠ 0 by exact_mod_cast hq)
  calc
    (q:ℂ) * channel q ζ j =
        ∑ k ∈ range q, fourier q (ζ^k) * ((ζ^k)^j)⁻¹ := by
      rw [channel, mul_sum]
      apply sum_congr rfl
      intro k _
      have he : (ζ^k)^q = 1 := by rw [← pow_mul, pow_mul', hz.pow_eq_one, one_pow]
      rw [fourier_eq he (pow_ne_zero _ (hz.ne_zero hq)), mul_assoc]
    _ = ∑ i ∈ range q, (green q i : ℂ) * ∑ k ∈ range q, (ζ^i / ζ^j)^k := by
      simp only [fourier, sum_mul, mul_sum]
      rw [sum_comm]
      apply sum_congr rfl
      intro i _
      apply sum_congr rfl
      intro k _
      rw [div_pow, ← pow_mul, ← pow_mul ζ k j, pow_mul' ζ k i, pow_mul' ζ k j,
          div_eq_mul_inv, mul_assoc]
    _ = _ := by
      rw [sum_eq_single_of_mem j (mem_range.mpr hj)]
      · rw [orthogonal hz hj hj, ite_eq_left rfl, mul_comm]
      · intro i hi hne
        rw [orthogonal hz (mem_range.mp hi) hj, ite_eq_right hne, mul_zero]

theorem kernel_angle {x : ℂ} (h : Complex.exp (2*x*Complex.I) ≠ 1) :
    kernel (Complex.exp (2*x*Complex.I)) = (4*Complex.sin x ^ 2)⁻¹ := by
  rw [kernel, ite_eq_right h, ← Complex.exp_neg, ← neg_mul]
  congr 1
  have hc := Complex.two_cos (2*x)
  rw [Complex.cos_two_mul_eq_one_sub] at hc
  linear_combination hc

theorem channel_periodic {ζ : ℂ} (hz : IsPrimitiveRoot ζ q) (j : ℕ) :
    channel q ζ j = channel q ζ (j%q) := by
  unfold channel
  apply sum_congr rfl
  intro k _
  have e : ζ ^ (j%q) = ζ ^ j := by rw [hz.eq_orderOf, pow_mod_orderOf]
  rw [← pow_mul, ← pow_mul ζ k (j%q), pow_mul' ζ k j, pow_mul' ζ k (j%q), e]

/-- The order-q spin lift in eigencharacter form, evaluated at z = ζ^k. -/
def spinChar (q : ℕ) (z : ℂ) : ℂ :=
  ((z^(q/2))⁻¹ + (z^((q+1)/2))⁻¹)/2

theorem spin_angle (ho : Odd q) (k : ℕ) :
    spinChar q (Complex.exp (2*Real.pi*Complex.I/q)^k) =
     (-1:ℂ)^k * Complex.cos ((Real.pi:ℂ)*k/q) := by
  rw [Nat.odd_iff] at ho
  have hn : (q:ℂ) ≠ 0 := by exact_mod_cast (show q ≠ 0 by omega)
  have he : (2:ℂ)*↑(q/2 : ℕ) + 1 = q := by
    exact_mod_cast (show 2*(q/2)+1 = q by omega)
  have he' : (2:ℂ)*↑((q+1)/2 : ℕ) = q+1 := by
    exact_mod_cast (show 2*((q+1)/2) = q+1 by omega)
  have h₀ : (↑(q/2 : ℕ) : ℂ) = ((q:ℂ)-1)/2 := by linear_combination he / 2
  have h₁ : (↑((q+1)/2 : ℕ) : ℂ) = ((q:ℂ)+1)/2 := by linear_combination he' / 2
  let z := 2*(Real.pi:ℂ)*Complex.I/q
  have e₀ : -(↑(q/2 : ℕ) * ((k:ℂ)*z)) =
      -(k*((Real.pi:ℂ)*Complex.I)) + ((Real.pi:ℂ)*k/q)*Complex.I := by
    rw [h₀]; unfold z; field_simp; ring
  have e₁ : -(↑((q+1)/2 : ℕ) * ((k:ℂ)*z)) =
      -(k*((Real.pi:ℂ)*Complex.I)) + (-((Real.pi:ℂ)*k/q))*Complex.I := by
    rw [h₁]; unfold z; field_simp; ring
  change spinChar q (Complex.exp z ^ k) = _
  rw [spinChar, ← Complex.exp_nat_mul, ← Complex.exp_nat_mul, ← Complex.exp_nat_mul,
      ← Complex.exp_neg, ← Complex.exp_neg, e₀, e₁, Complex.exp_add, Complex.exp_add,
      Complex.exp_neg, Complex.exp_nat_mul, Complex.exp_pi_mul_I, ← inv_pow, inv_neg, inv_one,
      Complex.cos]
  ring

def spinChannel (q : ℕ) (ζ : ℂ) (j : ℕ) : ℂ :=
  ∑ k ∈ range q, kernel (ζ^k) * ((ζ^k)^j)⁻¹ * spinChar q (ζ^k)

theorem spin_channel_eq {ζ : ℂ} (hz : IsPrimitiveRoot ζ q) (hq : 0 < q) (j : ℕ) :
    spinChannel q ζ j = (spinGreen q j : ℂ) := by
  calc
    _ = (channel q ζ (j+q/2) + channel q ζ (j+(q+1)/2))/2 := by
      unfold spinChannel spinChar channel
      rw [← sum_add_distrib, div_eq_mul_inv, sum_mul]
      apply sum_congr rfl
      intro k _
      rw [pow_add, pow_add, mul_inv, mul_inv]
      ring
    _ = _ := by
      rw [channel_periodic hz (j+q/2), channel_periodic hz (j+(q+1)/2),
        channel_eq hz (Nat.mod_lt _ hq), channel_eq hz (Nat.mod_lt _ hq)]
      simp [spinGreen]

/-- Extract the real spin responses from the determinant and character sum. -/
def lifted (ζ : ℂ) (j : Fin q) : ℝ := extract q (fun k => (spinChannel q ζ k).re) j

theorem lifted_eq {ζ : ℂ} (hz : IsPrimitiveRoot ζ q) (j : Fin q) :
    lifted ζ j = spinData j := by
  have hq : 0 < q := (Nat.zero_le j.val).trans_lt j.isLt
  simp [lifted, spinData, spin_channel_eq hz hq]

/-- Direct finite reconstruction, from the spin-character sum to minus
the normalized scalar channel. Both arrays start at the Fourier kernel. -/
theorem fourier_inverse {ζ : ℂ} (hz : IsPrimitiveRoot ζ q) (ho : Odd q) (j : Fin q) :
    ∃ h > 0, twice^[h] j = j ∧
      -extract q (fun k => (channel q ζ k).re) j =
       (∑ i ∈ range h, (1/2:ℝ)^i * lifted ζ (twice^[i] j)) / (1 - (1/2:ℝ)^h) := by
  obtain ⟨h,hh,he,hinv⟩ := reconstruct ho j
  refine ⟨h,hh,he,?_⟩
  have hq : 0 < q := (Nat.zero_le j.val).trans_lt j.isLt
  simp only [lifted_eq hz, ← hinv]
  simp [scalarData, extract, channel_eq hz j.isLt, channel_eq hz hq]

end Angular
end
