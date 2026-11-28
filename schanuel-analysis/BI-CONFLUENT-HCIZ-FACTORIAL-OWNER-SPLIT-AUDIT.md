# Bi-confluent HCIZ factorial owner-split audit

Date: 2026-11-28

## 0. Verdict

The factorial `F_n=prod_(k=0)^(n-1) k!` in the bi-confluent HCIZ lower
bound is not presently owned by the finite consecutive-node Hasse/Smith
complex.  The latter owns exactly the confluent Vandermonde factors already
present in the numerator of the HCIZ formula.  Changing from ordinary to
Hasse jets removes the corresponding cluster factors `F_r^s`; it neither
creates nor cancels `F_n`.

This is a same-object obstruction, not just a missing estimate.  For
`r=s=2`, both finite Hasse evaluation maps are unimodular, while `F_4=12`.
Thus even the smallest nontrivial instance has nonzero `2`- and `3`-adic
HCIZ factorial valuation with no finite Hasse determinant-line divisor to
own it.

```text
HCIZ_UNIVERSAL_FACTORIAL_IDEAL:                    (F_n)
FINITE_HASSE_TOP_EXTERIOR_IDEAL_PER_SIDE:          (F_s^(r^2))
ORDINARY_TO_HASSE_CLUSTER_IDEAL_PER_SIDE:          (F_r^s)
FINITE_TWO_SIDE_IDEAL_ALREADY_IN_HCIZ_NUMERATOR:   TRUE
EXISTING_DELTA_SATURATED_EDGE_HAS_RANK_N_OWNER:    FALSE
EXACT_F_N_SAME_OBJECT_CANCELLATION:                FALSE_FOR_EXISTING_OBJECTS
NAIVE_CONFLUENT_SHUFFLE_QUOTIENT_INTEGER:           FALSE
SIGNED_SHUFFLE_DIVISOR_CANDIDATE:                   WELL_DEFINED_BUT_UNATTACHED
SMALLEST_UNIMODULAR_COUNTEREXAMPLE:                (r,s,n)=(2,2,4)
HCIZ_RESIDUAL_INVERSE_EXPONENT:                    18/5
HCIZ_RESIDUAL_WITHIN_52_OVER_15:                   FALSE
BI_CONFLUENT_HCIZ_OWNER_SPLIT:                     OPEN
SCHANUEL_PROVED:                                   FALSE
```

## 1. The two finite Hasse complexes

Put `n=rs`.  Let `P_(<n)=Z[X]_(degree<n)` and let

```text
E^H_(s,r): P_(<n) -> direct_sum_(m=0)^(s-1) Z^r,
P |-> (P^[a](m))_(m,a),  0<=a<r,                  (1.1)
```

where `P^[a]` is the `a`-th Hasse derivative.  Regard this as the two-term
based complex

```text
C^H_(s,r)=[P_(<n) --E^H_(s,r)--> J^H_(s,r)]       (1.2)
```

in degrees zero and one.  Its determinant line is

```text
det C^H_(s,r)=det(J^H_(s,r)) tensor det(P_(<n))^(-1),
```

and its canonical rational section is `det E^H_(s,r)`.  The standard
confluent Vandermonde identity gives

```text
det E^H_(s,r)
 = +/- product_(0<=i<j<s)(j-i)^(r^2)
 = +/- F_s^(r^2),                                  (1.3)
```

where `F_t=prod_(k=0)^(t-1)k!`.

The bi-confluent collision has one copy for the `x` variables and one copy
for the `y` variables.  Therefore the finite Hasse collision complex is

```text
C_fin^H=C_x^H direct_sum C_y^H,
det(C_fin^H) section = F_s^(2r^2).                 (1.4)
```

The actual `x` nodes are `mU`; over `Z[U]`, (1.3) gains the primitive
monomial `U^(r^2 s(s-1)/2)`.  Its coefficient content remains one, so it
does not supply a hidden integer factorial ideal.

## 2. Ordinary versus Hasse normalization

For each cluster,

```text
P^(a)(m)=a! P^[a](m).
```

Consequently the comparison `J^H -> J^ord` has determinant `F_r` at one
cluster and `F_r^s` on one side.  On both collision sides,

```text
det(C_fin^ord) section
 =F_r^(2s) F_s^(2r^2).                             (2.1)
```

This is exactly the factorial/Vandermonde numerator in the lambda-zero
term of the established HCIZ formula

```text
D_(A,B)(log 2)
 >= F_r^(2s) F_s^(2r^2)
    (log 2)^(r^2 s(s-1)/2) / F_n.                 (2.2)
```

Thus (1.4) and (2.1) are already consumed in (2.2).  Adding their local
Smith lengths once more as a finite-place gain would count the same
determinant sections twice.  Hasse-normalizing one or both sides merely
deletes one or both copies of `F_r^s` from (2.1), while the denominator
`F_n` remains.

## 3. Where `F_n` actually lives

Before collision, the HCIZ identity for the `n by n` exponential kernel is

```text
det(exp(x_i y_j))
 = Delta(x) Delta(y) / F_n * I_n(x,y).             (3.1)
```

Hence `(F_n)` belongs to the universal rank-`n` exponential-kernel
normalization.  It is not the determinant ideal of either polynomial Hasse
evaluation complex (1.2).  A valid owner split would require a based chain
map from the actual finite endpoint to the same rank-`n` exponential-kernel
determinant line, together with an equality of local divisors after the
chosen ordinary/Hasse comparison.  No current Delta-saturated marked edge
has rank `n` or such a chain map: those edges are small cyclic quotient
objects, not the full GESD determinant line.

The necessary local statement is therefore not merely an inequality.  It
would have to exhibit one section `tau` on the actual endpoint satisfying,
for every prime `p`,

```text
v_p(tau) = v_p(F_n) - 2s v_p(F_r) - 2r^2 v_p(F_s)
```

with the terms adjusted consistently if Hasse normalization is used.  The
same section must map to the HCIZ top exterior class.  Existing Hasse Smith
data supply only `2r^2 v_p(F_s)` and normalization supplies only
`2s v_p(F_r)`; these are the numerator terms already shown in (2.2).

### 3.1 The proposed confluent shuffle quotient

There is a natural virtual determinant-line quantity.  Redistribute the
`n=rs` row observations over `R` nodes and `H=n/R` jets per node.  The
lambda-zero collision factor suggests

```text
Q_(r,s;R,H)
 =F_n/[F_H^R F_r^s F_R^(H^2) F_s^(r^2)].           (3.2)
```

For `R=s,H=r`, this is exactly `F_n` divided by the ordinary two-side
factor in (2.1).  It is tempting to call `Q` a confluent shuffle index from
the tensor product of local jet divided-power lattices to a global rank-`n`
Schur divided-power lattice.

That interpretation is false without an additional lattice construction:
`Q` is not always an integer.  Already in the original square geometry,

```text
(r,s;R,H)=(9,3;3,9)  ==>  v_2(Q)=-9.               (3.3)
```

More small failures occur at `(r,s)=(3,3),(5,3),(4,5)`.  Thus there is no
uniform inclusion of the proposed local tensor lattice into the global
lattice in the asserted direction.

What is well-defined is the **signed shuffle divisor**

```text
sh_p(r,s;R,H)
 =v_p(F_n)-R v_p(F_H)-s v_p(F_r)
  -H^2 v_p(F_R)-r^2 v_p(F_s).                      (3.4)
```

This is a fractional determinant-line ideal, not a finite cokernel order.
Its positive and negative parts record opposite lattice inclusions prime by
prime.  It becomes a usable arithmetic tool only if a new global
divided-power/Schur complex is constructed and a based chain map attaches
its determinant line to the actual Delta/log endpoint.  Without that map,
even parameter choices for which all `sh_p>=0` give only an abstract
integer, not an HCIZ cancellation theorem.

## 4. Exact local valuations and small counterexamples

For `t=qd+e`, `0<=e<d`,

```text
sum_(k=0)^(t-1) floor(k/d)=d q(q-1)/2+q e.
```

Legendre's formula therefore gives the exact finite sum

```text
v_p(F_t)=sum_(ell>=1)
 [p^ell q_ell(q_ell-1)/2+q_ell e_ell],             (4.1)
```

where `t=q_ell p^ell+e_ell`.

Three audited cases separate the owners.

```text
(r,s)=(2,2): F_4=12, two-sided Hasse ideal=1,
             two-sided ordinary ideal=1.

(r,s)=(3,2): F_6=2^8 3^3 5,
             two-sided Hasse ideal=1,
             two-sided ordinary ideal=2^4.

(r,s)=(2,3): F_6=2^8 3^3 5,
             two-sided Hasse ideal=2^8,
             two-sided ordinary ideal=2^8.
```

In the last case the full `2`-part happens to agree, but the `3`- and
`5`-parts are absent.  This is a useful warning: agreement at one prime is
not a global owner identification.  Exact Smith computations give

```text
SNF(E^H_(2,2))=(1,1,1,1),
SNF(E^H_(2,3))=(1,1,1,1,1,1),
SNF(E^H_(3,2))=(1,1,1,1,4,4).
```

The first two are especially decisive: arbitrary jet multiplicity at two
consecutive nodes can have unit Hasse top exterior while `F_(2r)` is highly
nonunit.

## 5. Budget consequence

On the actual scales

```text
r=N^(6/5+o(1)),  s=N^(3/5+o(1)),  n=rs,
```

Barnes asymptotics yield

```text
log F_n-2s log F_r-2r^2 log F_s
 =(n^2/2) log(r/s)+O(n^2+r^2s log r).              (5.1)
```

The leading power is `N^(18/5+o(1))`, whereas the permitted final height
power is `N^(52/15+o(1))`.  The finite Hasse determinant in (1.4) cannot be
subtracted again, because it is already the `F_s^(2r^2)` numerator in
(5.1).  The ordinary/Hasse comparison has power only `3` and also is
already included.

Therefore the present objects do not reduce the HCIZ inverse exponent:

```text
18/5 = 54/15 > 52/15.
```

A new rank-`n`, same-object arithmetic complex could in principle change
this verdict, but it must come with the chain map and local divisor identity
of Section 3.  Merely combining existing Delta-saturated cyclic edges with
the Hasse evaluation determinant is not such a construction.

## 6. Boundary of the conclusion

This audit does not prove that an HCIZ owner split is impossible.  It proves
that the currently available finite-node Hasse/Smith and Delta-saturated
objects do not provide it, under either consistent normalization.  A future
positive result must add a genuinely new same-object rank-`n` endpoint, a
node theorem with node count comparable to the jet multiplicity, or a
different observation determinant line.  The HCIZ trace-cap audit rules out
a stronger saddle of the same positive-Schur object.  Until then the
quantitative GESD attachment remains open and Schanuel is not proved.
