# T4 half-rank Delta-cyclic module and maximal-image audit

## 0. Outcome

The raw global quotient used by the moving-character bridge is not always a
`Z_p[Delta]`-module.  Its relation lattice

```text
N=W^+ + L_T D_der(P_-)
```

need not be stable under `Delta`.  The smallest failure in the declared
positive-residual scan is

```text
(q,B,T,p)=(11,9,45,3).                              (0.1)
```

Thus a proof that begins by treating `A/N` as a cyclic
`Z_p[Delta]`-module is invalid in general.

There is a canonical repair: replace `N` by its finite `Delta`-stable closure

```text
Nbar=N+Delta N+Delta^2 N+... .                      (0.2)
```

In all sixteen audited positive-residual families, `A/Nbar` is cyclic as a
module over the local truncated operator ring, while the first-difference
image remains a maximal-order cyclic subgroup and the terminal functional
still descends.  Hence the moving character survives the repair.

However, cyclicity of a `Z_p[Delta]`-module alone does not imply that the
first-difference image is cyclic or maximal.  A separate half-rank theorem
about that distinguished image is still required.

## 1. The raw module obstruction

Retain the basis-free lattices

```text
A=W^-=sum_(k=1)^T Delta^k P_-,
N=W^+ + L_T D_der(P_-).                             (1.1)
```

The ambient forward difference preserves `A` and `W^+`.  But

```text
Delta(L_T D_der f)=L_T D_der(Delta f),              (1.2)
```

and `Delta f` need not lie in the finite-window lattice `P_-`.  Therefore
(1.2) does not formally belong to `L_TD_der(P_-)`.

For (0.1), exact HNF coordinates of `Delta N` relative to `N` contain the
entry

```text
1302542861595744023319134/3                         (1.3)
```

at coordinate `(35,10)`.  Hence

```text
Delta N not_subset N over Z_3.                      (1.4)
```

Every positive-residual family in the prior scan with `q<=10` is stable, as
are the preceding `q=11` records

```text
(11,6,30,2), (11,7,35,2),
(11,9,33,2), (11,9,45,2).                           (1.5)
```

Thus (0.1) is the first failure in the declared lexicographic scan through
`q=11`; this is finite minimality, not a global theorem.

## 2. Canonical Delta-stable closure

Because `Delta` is nilpotent on polynomials of degree at most `T-1`, the sum
(0.2) stabilizes after at most `T` steps.  It is the least `Delta`-stable
lattice containing `N`.  Put

```text
Gbar=A/Nbar,
Hbar=(Delta P_-+Nbar)/Nbar.                         (2.1)
```

Now `Gbar` is genuinely a module over

```text
R_h=(Z/p^h)[delta]/(delta^T),                       (2.2)
```

where `p^h` is its exponent and `delta` acts by `Delta`.  The ring (2.2) is
local with maximal ideal `(p,delta)`.

By Nakayama's lemma,

```text
Gbar is cyclic over R_h
iff dim_Fp Gbar/(p,delta)Gbar = 1.                  (2.3)
```

Equation (2.3) is basis independent and is checked by one rank computation
modulo `p`.

## 3. Exact closure data

All sixteen audited families satisfy (2.3).  The three raw-instability cases
and their repaired Smith data are

```text
(q,B,T,p;eta)       closure steps   Smith_p(Gbar)       Smith_p(Hbar)
(11,9,45,3;2)       1               1^2,2^8             2
(11,10,46,3;2)      2               1^3,2^8             2
(12,10,55,3;3)      2               1^12,3^8            3.             (3.1)
```

For every stable family the closure takes zero steps and the previous
maximal-cyclic data are unchanged.  In every one of the sixteen cases,

```text
dim_Fp Gbar/(p,delta)Gbar=1,
Hbar is cyclic,
exponent(Hbar)=exponent(Gbar),                      (3.2)
```

and the terminal functional is zero on
`Delta P_- intersect Nbar`.  Thus it descends to `Hbar` and remains
surjective onto `C_T`.

The closure can remove irrelevant torsion without removing the terminal
layer.  For the extremal family the raw group had exponents `1^10,3^10`,
whereas the repaired group has `1^12,3^8`; the maximal exponent three and
terminal residual of length three survive.

## 4. Why cyclic module structure is insufficient

Let

```text
R=F_p[delta]/(delta^2),       G=R.                  (4.1)
```

Then `G` is cyclic as an `R`-module and

```text
dim_Fp G/(delta)G=1.                                (4.2)
```

But as an additive group `G=(Z/p)^2`.  Taking the distinguished subgroup
`H=G` gives a noncyclic `H`.  Thus neither cyclicity over the operator ring
nor the Nakayama dimension-one condition implies that an arbitrarily
specified image subgroup is cyclic.

Likewise, the ideal `(delta)` is cyclic additively but need not have the same
exponent or terminal functional as a different distinguished image in more
general cyclic operator modules.  The geometry identifying
`Hbar=(Delta P_-+Nbar)/Nbar` remains essential.

## 5. Corrected half-rank target

The operator route must use the following strengthened statement.

### Delta-saturated half-rank maximal cyclic image lemma

After removal of the Newton-paid subgroup:

1. form `Nbar` by (0.2);
2. `Gbar=A/Nbar` satisfies the Nakayama condition (2.3);
3. the distinguished image `Hbar` is cyclic and has the exponent of `Gbar`;
4. the terminal leading-coefficient functional kills
   `Delta P_- intersect Nbar`.

Items 2-4 construct the moving character by the maximal cyclic direct-
summand lemma.  The finite computations verify all four items in sixteen
positive-residual families, but half rank has not yet been proved to force
them.

The common balanced Pade anchor proves finite generation and supplies an
explicit matrix model.  It does not by itself control the `Delta`-stable
closure or show that the distinguished first-difference image is the maximal
cyclic layer.

## 6. Status

```text
RAW_N_IS_DELTA_STABLE: FALSE
SMALLEST_SCANNED_STABILITY_FAILURE: (11,9,45,3)
CANONICAL_DELTA_STABLE_CLOSURE: PROVED
CYCLIC_OPERATOR_MODULE_AFTER_CLOSURE_IN_16_FAMILIES: VERIFIED
MAXIMAL_CYCLIC_TERMINAL_IMAGE_AFTER_CLOSURE_IN_16_FAMILIES: VERIFIED
CYCLIC_OPERATOR_MODULE_ALONE_IMPLIES_H_CYCLIC: FALSE
DELTA_SATURATED_HALFRANK_MAXIMAL_CYCLIC_IMAGE_LEMMA: OPEN
GENERAL_GLOBAL_ZEROWINDOW_ANTIDIFFERENCE_BRIDGE: OPEN
GENERAL_ONE_LCM_ANNIHILATOR: OPEN
SCHANUEL_PROVED: FALSE
```

## 7. Reproduction

Run:

```powershell
python computations/check_t4_halfrank_delta_cyclic_module_maximal_image.py
```

