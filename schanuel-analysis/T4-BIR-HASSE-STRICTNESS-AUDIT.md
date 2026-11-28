# T4 BIR--Hasse strictness audit

Date: 2026-11-26

## 1. Verdict

The naive target is false. A fixed monic Rees/Schreyer basis need not remain
a Groebner basis after every derivative, a raw degree window need not be
stable under the derivation, and full componentwise jet evaluation need not
annihilate a non-tangent relation. None is a valid BIR--Hasse supplier.

There is an exact sufficient criterion: prolong a cleared chain contraction
on a shift-correct finite window, rather than separate annihilator statements
on graded pieces. Hasse prolongation then preserves the original clearing
power `D_p^L`; it does not multiply it by jet order or Betti rank.

This audit does not construct such contractions uniformly for an arbitrary
fixed prime. Gate G therefore remains partial.

## 2. Controlled-contraction strictness theorem

Let `R=Z[1/D]`, let `(C,d)` be a finite based free complex obtained from one
fixed monic graded Rees/Schreyer resolution, and let `W_T C` be a finite
shift-correct window. Suppose that, for every required `T`, based maps
`i_T, pi_T, H_T` on the original integral lattices satisfy

```text
pi_T i_T=id,
d H_T+H_T d=D^L(id-i_T pi_T).                              (2.1)
```

Assume also:

1. the derivation has filtration degree at most zero, or the window has an
   explicitly budgeted order-`h` halo;
2. all maps in (2.1) have forward-closed support in that enlarged window and
   respect homogeneous source shifts;
3. `pi_T` is the saturated normal-form projection and the constant label is
   compatible with it;
4. evaluation is the lowest-jet augmentation
   `epsilon_h=epsilon composed with pr_0`, or a separately constructed full
   conormal augmentation.

Then integral Hasse functoriality gives

```text
J_h(d)J_h(H_T)+J_h(H_T)J_h(d)
  =D^L(id-J_h(i_T pi_T)).                                  (2.2)
```

Thus prolonged positive homology is killed on the same lattice by the same
`D^L`; saturated `H_0` is represented by the prolonged normal-form summand;
and lowest-jet evaluation is an augmentation. No assertion that the
individual matrices `delta^a(d_i)` are Groebner bases is needed. This is a
sufficient theorem, not an existence theorem for (2.1).

## 3. Exact failures of the naive formulation

### 3.1 A fixed raw window need not be derivative-stable

In `Z[x]`, take `delta=x^2 d/dx` and the monic prime `(x)`. Then

```text
delta^a(x)=a! x^(a+1).
```

Every derivative order leaves the preceding degree window. A same-window
claim requires a filtration-nonincreasing derivation. Filtration degree
`c>0` needs a halo of at least `hc`, or an equivalent support estimate.

### 3.2 Ignoring source shifts destroys strictness

Multiplication by `x` is the homogeneous map `S(-1)->S`. Projecting both
source and target to an unshifted degree-zero window turns it into zero and
creates a spurious kernel. Shift-aware order-ideal windows are necessary,
even for the principal monic ideal `(x)`.

### 3.3 Full jet evaluation can fail

For `(x)` and `delta=d/dx`, evaluation at `x=0` gives

```text
J_1(x)|_(x=0)=[[0,0],[1,0]].
```

Componentwise evaluation is not an augmentation: it sees the returned unit.
The lowest-jet row `[1,0]` does annihilate this matrix. If every jet component
must remain, the target must be enlarged to the actual conormal augmentation;
tangency cannot be silently assumed.

## 4. Why graded annihilation is insufficient

If each of `L` successive graded quotients is killed by `D`, the filtered
module may have exponent `D^L`. The cyclic group `Z/D^L Z` with its standard
`D`-adic filtration realizes the bound. If a base BIR argument only supplies
`D^(L_p)` on each of `h+1` Hasse layers, the logical worst case is

```text
D^(L_p(h+1)),                                               (4.1)
```

not `D^(L_p)`. In the present scaling `L_p=O(A)` and `h=K`; the exponent cost
has power `t0+s0=2.48`, above `u=1.35`. Associated-graded exactness is
therefore unusable for the budget. Identity (2.1), or an equivalent one-copy
Bockstein splitting, is essential.

## 5. Positive finite model

For the monic prime `(x)`, use the shifted map

```text
S_<=T-1 --x--> S_<=T.
```

For every checked `1<=T<=7` and `0<=h<=6`, the truncated Hasse matrix has
only unit nonzero Smith factors and free cokernel rank `h+1`. A separate
based contractible polynomial complex verifies (2.2) through order seven
with `D=2`, `L=3`: the clearing scalar is `8` before and after prolongation.
This tests the criterion; it is not a proof for an arbitrary relation prime.

## 6. Fixed-prime existence update and remaining obligation

`T4-BIR-HASSE-CONTRACTION-EXISTENCE.md` now constructs the maps in (2.1) on
the relation factor from the fixed localized monic Rees/Schreyer package.
The construction uses standard-monomial division, its graded Schreyer
homotopy, and the connection-Hasse functor. It gives `L=O_p(T)` without a
jet-order multiplier. What remains to be produced on the complete jointly
growing four-face windows is:

```text
literal identification of the relation retract with the production bulk;
primitive integral descent at primes dividing the fixed localization;
same-object compatibility with evaluation and the BIR cyclic consumer.
```

Thus arbitrary fixed-prime localized relation-factor contraction existence
is closed under the advertised monic input. Arbitrary fixed-prime integral
BIR--Hasse applicability is still open.

## 7. Low-memory checker

Run

```text
python computations/t4_bir_hasse_strictness.py
```

It checks the lifted contraction, shifted principal windows and Smith forms,
all three counterexamples, and sharp filtered exponent growth. It reports

```text
same_monic_basis_for_derivatives_required=False,
controlled_chain_contraction_required=True,
localized_relation_factor_existence_checked_elsewhere=True,
arbitrary_fixed_prime_complete_bir_closed=False,
BIR_HASSE_STRICTNESS=PASS.
```
