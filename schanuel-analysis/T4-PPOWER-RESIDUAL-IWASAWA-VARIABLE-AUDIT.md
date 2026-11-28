# T4 p-power modulus, lattice scaling, and residual-variable audit

## 0. Outcome

None of the three proposed replacements currently gives both a genuine
infinite Iwasawa direction and compatible control of the Delta-saturated
terminal marked line.

```text
p-power reduction of a fixed Gbar: finite and eventually constant;
uniform scaling of P,A,Nbar,D: the same quotient in renamed bases;
one-sided scaling A/p^n Nbar: a genuine inverse system, but the marked
  first-difference image need not remain cyclic;
residual exponent e: a fixed invariant, not a freely variable layer.       (0.1)
```

The one-sided scaling construction is mathematically legitimate and may be
useful as a completed-lattice device.  It is not a control theorem for the
original maximal cyclic terminal image.

## 1. Finite-modulus reduction theorem

Fix one Delta-stable finite quotient

```text
Gbar=A/Nbar,
Hbar=(D+Nbar)/Nbar,                                  (1.1)
```

and suppose `p^h Gbar=0`.  The canonical modulus layers are

```text
Gbar_n=Gbar/p^n Gbar
       =A/(Nbar+p^n A),
Gbar_(n+1) -> Gbar_n.                                (1.2)
```

Because `Nbar` is Delta-stable, every map in (1.2) commutes with Delta.  The
image `Hbar_n` of `Hbar` is also compatible.  If a terminal character has
target `Z/p^eta`, its reductions to `Z/p^min(n,eta)` form a compatible
finite marked system.

This is not an infinite arithmetic layer.  For every `n>=h`,

```text
Gbar_n=Gbar,   Hbar_n=Hbar.                           (1.3)
```

More explicitly, if the positive Smith exponents of `Gbar` are `a_i`, those
of `Gbar_n` are `min(a_i,n)`.  Hence the inverse limit of (1.2) is just
`Gbar`, not a new compact module.

For the audited extremal Delta-closed quotient with exponents

```text
1^12,3^8,                                               (1.4)
```

the successive data are `1^20`, then `1^12,2^8`, then `1^12,3^8`; every
later layer is identical to the third.  Calling the index `n` an Iwasawa
variable does not change this stabilization.

## 2. Uniform lattice scaling is formal

Scale the complete marked diagram by the same factor:

```text
P_n=p^(-n)P, A_n=p^(-n)A, Nbar_n=p^(-n)Nbar,
D_n=p^(-n)D.                                          (2.1)
```

Multiplication by `p^n` gives canonical isomorphisms

```text
A_n/Nbar_n ~= A/Nbar,
(D_n+Nbar_n)/Nbar_n ~= (D+Nbar)/Nbar.                 (2.2)
```

They intertwine Delta.  Presentation matrices and Smith factors are
unchanged in the scaled bases.  Thus uniform scaling is literally the same
finite group and marked line; it is not a new layer.

Scaling only a displayed basis while leaving the intrinsic lattices fixed is
also a coordinate change.  Genuine growth requires scaling one lattice
relative to another.

## 3. One-sided scaling: a true tower with the wrong marked image

Since `p^(n+1)Nbar subset p^n Nbar`, one can form the genuine inverse system

```text
K_n=A/p^n Nbar,
K_(n+1) -> K_n.                                       (3.1)
```

Delta-stability of `Nbar` makes (3.1) Delta-compatible.  If `Nbar` has
full rank `r` in `A` and local Smith exponents `a_1,...,a_r`, then

```text
K_n has Smith exponents n+a_1,...,n+a_r,
ker(K_(n+1)->K_n)=(Z/p)^r.                            (3.2)
```

Thus (3.1) is real growth, and its inverse limit is a rank-`r` Z_p lattice.
But the original finite quotient only records the positive `a_i`; scaling
activates every unit Smith direction as a new `Z/p^n` factor.

This destroys maximal cyclicity in the smallest possible model.  Let

```text
A=Z_p e_1 direct_sum Z_p e_2,
Nbar=Z_p e_1 direct_sum p^h Z_p e_2,
D=A, Delta=0.                                          (3.3)
```

At level zero,

```text
Gbar=Hbar=Z/p^h,                                      (3.4)
```

so the distinguished image is cyclic and has the exponent of the ambient
group.  At every `n>=1`, however,

```text
K_n=(Z/p^n) direct_sum (Z/p^(n+h)),
(D+p^n Nbar)/p^n Nbar=K_n.                            (3.5)
```

The marked image is no longer cyclic.  All relations are Delta-stable, all
transition maps are surjective, and the control kernels have constant rank
two.  Therefore perfect inverse-system control plus Delta compatibility does
not preserve the property needed by the T4 bridge.

A separate rank-one sublattice inside `D` could repair (3.5), but constructing
such a canonical terminal line and proving it survives every T4 relation is
exactly the missing maximal-cyclic-image theorem, not a consequence of
scaling.

## 4. Why residual exponent e is not a layer

For fixed `(q,B,T,p)`, the residual exponent

```text
eta=alpha_minus(T)-alpha_plus(T)
    -v_p(floor(T/B)!/floor(T/(B+1))!)                 (4.1)
```

is a computed invariant.  It is not an independent parameter in the
definition of `P`, `A`, `Nbar`, or `D`.  Values `m<=eta` merely reduce one
terminal character

```text
Hbar -> Z/p^eta -> Z/p^m.                             (4.2)
```

This gives a finite chain of targets, not new source groups.  Increasing
`eta` requires changing `q`, `B`, or `T`, whose transition-map obstructions
were established separately.

There is also an intrinsic lifting obstruction.  The identity terminal map

```text
Z/p^h -> Z/p^h                                       (4.3)
```

has no lift to `Z/p^(h+1)` reducing to (4.3): an element of `Z/p^(h+1)`
killed by `p^h` is divisible by `p`, so its reduction cannot be `1`.  A
surjective marked character cannot be extended beyond the exponent of its
finite source.

Consequently, treating `e` as unbounded either repeats reductions of the same
character or asks for nonexistent surjective lifts.

## 5. Classification of the three candidates

The distinction between formal and genuine layers is now exact.

```text
Construction                 Infinite growth   Delta compatible   marked H cyclic
Gbar/p^n Gbar                no                yes                yes, then stable
p^(-n)A/p^(-n)Nbar          no                yes                unchanged
A/p^n Nbar                   yes               yes                false in general
targets Z/p^m, m<=eta        no                yes                same finite map
targets beyond eta           not canonical      n/a                lift may not exist
                                                                    (5.1)
```

Therefore these operations do not yet produce the desired inverse system.
A viable new tower must add data: a canonical rank-one terminal sublattice
`L subset D`, compatible transition maps on `L`, and a uniform proof that
its finite-level image remains a maximal-order direct summand after
Delta-saturated relations.

## 6. Status

```text
PPOWER_REDUCTION_TOWER_IS_EVENTUALLY_CONSTANT: TRUE
PPOWER_REDUCTION_CREATES_A_NEW_IWASAWA_MODULE: FALSE
UNIFORM_LATTICE_SCALING_IS_A_NEW_LAYER: FALSE
ONE_SIDED_RELATION_SCALING_IS_A_GENUINE_TOWER: TRUE
ONE_SIDED_SCALING_IS_DELTA_COMPATIBLE: TRUE
ONE_SIDED_SCALING_PRESERVES_MAXIMAL_CYCLIC_MARKED_IMAGE: FALSE
RESIDUAL_EXPONENT_IS_AN_INDEPENDENT_IWASAWA_VARIABLE: FALSE
SURJECTIVE_TERMINAL_CHARACTER_LIFTS_BEYOND_SOURCE_EXPONENT: FALSE
CANONICAL_RANK_ONE_TERMINAL_SUBLATTICE: NOT_CONSTRUCTED
DELTA_SATURATED_HALFRANK_MAXIMAL_CYCLIC_IMAGE_LEMMA: OPEN
SCHANUEL_PROVED: FALSE
```

## 7. Reproduction

Run:

```powershell
python computations/check_t4_p_power_residual_iwasawa_variable.py
```

The checker stores only Smith-exponent tuples and small residue lists; it
does not construct any large Hasse matrix.
