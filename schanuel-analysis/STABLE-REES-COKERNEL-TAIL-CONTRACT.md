# StableReesCokernelTail: a checkable supplier contract

## 1. Scope

This contract isolates the algebraic object that a stable-coordinate supplier
must return.  It is deliberately stronger than a list of finite-window rank
tests and deliberately weaker than an arbitrary-prime theorem.

The contract has two coefficient modes.

- **Integral mode:** the coefficient ring is `Z`.  Primitive image, free
  cokernel, and integral Smith conclusions are available.
- **Localized mode:** the coefficient ring is `Z[1/D]`.  The same conclusions
  hold only after localization.  No primitive statement over `Z` is permitted
  until every prime dividing `D` has been audited separately.

The checked positive instance below is integral and is only
`p=(Y-X^2)`, with `wt(X)=1`, `wt(Y)=2`.

## 2. Required returned object

A supplier claiming `StableReesCokernelTail(D,q0)` must return the following
data, not merely assert their existence.

### SR1. One fixed Rees presentation

There is one finite graded presentation over one fixed graded polynomial
algebra `S=A[t,X_1,...,X_n]`, where `A=Z[1/D]`,

```
Phi^Rees : F_1 -> F_0,       C = coker(Phi^Rees),
```

with `F_0,F_1` finite graded free `S`-modules.

All finite windows are functorial truncations or specializations of this same
presentation.  A fresh unrelated matrix for every cutoff does not satisfy
SR1.

### SR2. Strictness, expressed as `t`-torsion-freeness

Multiplication by `t` on `C` is injective.  Equivalently,

```
(im Phi^Rees : t^infinity) = im Phi^Rees.
```

This must be proved for the fixed module.  Testing the equality in finitely
many windows is not an all-degree proof.

### SR3. Monic Groebner-Schreyer data in the coefficient ring

The supplier returns a fixed monic Groebner basis for `im Phi^Rees` and a
compatible monic Schreyer basis/resolution.  Reduction and syzygy reduction
must stay over `A`; denominators hidden in a field computation are forbidden.
The filtered Schreyer maps must be strict, so truncation does not lose a
boundary at the edge of a window.

For a principal monic relation the length-one relation presentation itself is
the relevant Schreyer datum; no higher syzygy is being silently assumed.

### SR4. An eventual standard-monomial tail

The supplier returns a based graded standard-monomial module `L` and a cutoff
`q0` such that every `q>=q0` has a based decomposition

```
L_<=q = L_<q0  direct_sum  U_q0 direct_sum ... direct_sum U_q,
```

and the transition `j_q:L_<=q -> L_<=q+1` is the displayed coordinate
inclusion.  The layer ranks may vary; the contract does not incorrectly
require the cumulative rank to stabilize.  More generally, finitely many
eventual monomial rays are allowed, provided their shift rule is returned.

The normal-form maps `rho_q:F_{0,<=q}->L_<=q` and relation maps `d_q` must
intertwine the window inclusions:

```
rho_(q+1) i_q = j_q rho_q,
i_q d_q = d_(q+1) i'_q.
```

### SR5. Integral splitting certificate

In integral mode the supplier returns a standard-monomial section `s_q` and a
boundary basis such that

```
[s_q | d_q] in GL_n(Z),       rho_q s_q = I,       rho_q d_q = 0.
```

A contraction giving the same integral direct-sum decomposition is an
equivalent certificate.  In localized mode replace `GL_n(Z)` by
`GL_n(Z[1/D])`; that does not imply the integral statement.

### SR6. Effective coefficient-height bound

The fixed Groebner-Schreyer data, the tail shift, `rho_q`, `s_q`, and the
transition matrices come with an explicit coefficient-height bound.  A rank
bound alone is insufficient.  Polynomial height is enough for the intended
use; constant height is allowed.

## 3. Consequences of the contract

SR1--SR4 give a single strict family rather than a sequence of accidental
finite computations.  SR4 makes every tail transition a direct-summand
inclusion.  Hence its cokernel is free and the transition is primitive.

In integral mode, SR5 implies

- `im(d_q)` is saturated in the ambient lattice;
- `coker(d_q)` is exactly the standard-monomial lattice `L_<=q`;
- every nonzero Smith factor of `d_q` is `1`;
- the induced quotient map `bar(rho_q)` is the identity in the returned basis,
  so all of its Smith factors are `1`;
- `j_q` has matrix `[I;0]`, free cokernel, index one, and only unit Smith
  factors.

SR6 turns these qualitative assertions into usable arithmetic control.  If
all emitted matrices have coefficient height at most `H(q)`, determinant and
minor estimates may use that explicit `H(q)`.  The contract does not by itself
bound an unrelated Archimedean metric or prove a Roy-system comparison.

## 4. Complete checked instance: `p=(Y-X^2)`

Take

```
C = Z[t,X,Y]/(Y-X^2).
```

The monic leading term is `Y`, and substitution `Y->X^2` gives the explicit
isomorphism `C = Z[t,X]`.  Thus multiplication by `t` is injective in all
degrees, proving SR2 without finite extrapolation.  The relation is principal
and monic, so its length-one presentation is strict and has no higher
Schreyer obstruction.

At weight cutoff `T`, the standard monomials are

```
1, X, ..., X^T,
```

and `L_T=<1,X,...,X^T>_Z`.  The new layer has basis `X^(T+1)`, and
`L_T -> L_(T+1)` is `[I;0]`.  Every ambient monomial `X^a Y^b` reduces to
`X^(a+2b)`.  Ordering the pure `X` section first and the multiples of
`Y-X^2` second produces a unimodular square matrix in every cutoff.  All
nonzero coefficients are `+1` or `-1`, so the logarithmic coefficient height
is `0`.

`computations/stable_rees_cokernel_tail_contract.py` checks cutoffs `0..12`:
the two inclusion squares, unimodular decomposition, primitive adjacent
transition, free rank-one transition cokernel, and unit Smith factors.  Its
all-cutoff conclusion rests on the displayed formulas and the quotient-ring
isomorphism; the finite loop is regression coverage, not induction by sample.

This instance proves the contract for this monic principal prime only.  It
does not prove SR1--SR6 for an arbitrary prime ideal.

## 5. Actual-production acceptance table

| Contract field | `p=(Y-X^2)` instance | Current actual production object |
|---|---|---|
| SR1 fixed Rees presentation | **PASS**: one principal presentation | **MISSING**: no single fixed Rees cokernel has been returned for the full labelled/conormal endpoint |
| SR2 `t`-torsion-free | **PASS**: quotient is `Z[t,X]` | **MISSING**: finite transition checks are not a colon or injectivity proof for a fixed actual module |
| SR3 monic strict Groebner-Schreyer | **PASS**: monic principal relation, length one | **PARTIAL**: available for the monic product subclass; arbitrary-prime and full coupled conormal strictness are not returned |
| SR4 eventual standard tail | **PASS**: one ray `1,X,X^2,...` | **PARTIAL**: recentered positive actual-label transitions are stable, but are not yet identified with a fixed relation-normal-form tail; the left boundary may be lost |
| SR5 integral splitting | **PASS**: `[section|boundary]` is unimodular | **PARTIAL/MISSING**: the monic product totalization passes; the actual componentwise evaluation row is not a degree-zero chain augmentation (`lambda d_1 != 0`) |
| Primitive transition | **PASS**: coordinate inclusion | **PASS only for the recentered positive actual-label system**; literal adjacent inclusions induce zero on the saturated free quotient |
| Height certificate | **PASS**: coefficient height zero | **MISSING** for the full production chain maps, returned faces, and metric comparison |
| Smith conclusion | **PASS**: all relevant factors are `1` | **NOT TRANSFERABLE**: separate actual endpoints contain a factor/content `3`; those data cannot be merged with this prototype |
| Roy/metric interface | Outside this algebraic instance | **MISSING**: stable columns have not been integrated with the required Archimedean norm/metric comparison |

The next admissible production step is therefore not another isolated Smith
calculation.  It is to return one fixed actual Rees presentation together with
its `t`-colon proof, strict chain-valued augmentation
`rho_0 d_1 = delta_G rho_1`, tail basis, and integral splitting.  Only then may
the primitive and height conclusions above be applied to that endpoint.

## 6. Non-claims

This contract does **not** claim:

- a theorem for every prime ideal;
- integral descent from a computation over `Q` or `Z[1/D]`;
- that Artin-Rees alone proves `t`-torsion-freeness or primitive image;
- that a recentered transition preserves the missing left boundary;
- that stable algebraic coordinates already supply the required
  Archimedean/Roy metric control.
