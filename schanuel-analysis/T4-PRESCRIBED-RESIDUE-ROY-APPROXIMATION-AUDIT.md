# Prescribed-residue Roy approximation after origin filtration

Date: 2026-11-27

## 1. Verdict

The proposed congruence

```text
P_N congruent to Z modulo M_N
```

cannot hold for the actual Waldschmidt/Roy-small auxiliary polynomials once
`M_N>1`.  This is an exact arithmetic contradiction, not a shortage in the
Minkowski volume budget.  The disk-small bound forces

```text
(D P_N)(0,1)=0,                 D=partial_Z+W partial_W,
```

whereas coefficientwise congruence to `Z` forces

```text
(D P_N)(0,1) congruent to 1 modulo M_N.
```

No correction by a direction in the origin-jet kernel can change this.
Consequently a slowly growing primorial, including the prime two, does not
repair the construction; neither does any other modulus greater than one.

There is a second, output-side obstruction.  Put

```text
q_h(V)=(D^h P)(V,3),             0<=h<H.
```

For `H<T`, where all origin jets of order below `T` vanish, every `q_h(0)` is
even.  Hence

```text
(q_0,...,q_(H-1)) is contained in the maximal ideal (2,V) of Z[V].
```

Thus the elimination content cannot be one for any actual candidate.  The
full, unfiltered operator has the local witness `P=Z`, but that witness lies
outside the exact origin filtration and is irrelevant to the selected
Waldschmidt sequence.

This does **not** make every nonprimitive return useless.  The exact
constant-extraction multiplier `(H-1)!`, proved in
`T4-CONSTANT-CERTIFICATE-EXTRACTION-AUDIT.md`, has subcritical logarithmic
cost at the current exponents.  It may enter the final Common--Roy product
formula as a controlled isogeny factor only if its finite valuations and
archimedean height are attached to the same endpoint and charged exactly
once.  Those interface conditions are stated in Section 5; they are not yet
proved for the current endpoint.

```text
P_N == Z (mod M_N), M_N>1, WITH ORIGIN FILTRATION: IMPOSSIBLE
PRIMORIAL PRESCRIBED-RESIDUE ROUTE: REFUTED
ORIGIN-KERNEL CORRECTION OF THAT RESIDUE: IMPOSSIBLE
ACTUAL OUTPUT UNIT IDEAL: IMPOSSIBLE (contained in (2,V))
INHOMOGENEOUS VOLUME COST IF UNOBSTRUCTED: SUBCRITICAL
TRANSLATED-COSET COVERING FROM CURRENT SHORT FAMILY: NOT SUPPLIED
(H-1)! CONTROLLED ISOGENY COST: SUBCRITICAL
ONCE-PAID COMMONROY USE OF THAT ISOGENY: CONDITIONAL
LITERAL Q_T4 RETURN: OPEN
GATE I: OPEN
SCHANUEL PROVED: FALSE
```

The excluded Masullo manuscript is not read, cited, mined, or used.

## 2. Exact origin/output collision

Write

```text
P(Z,W)=sum_(j=0)^B sum_(i=0)^A x_(j,i) Z^i W^j.
```

The `k`-th origin jet is

```text
(D^kP)(0,1)
 =sum_(j,i) binom(k,i) i! j^(k-i) x_(j,i),              (2.1)
```

where terms with `i>k` are zero.  The constant coefficient of the returned
polynomial is

```text
q_h(0)=(D^hP)(0,3)
 =sum_(j,i) 3^j binom(h,i) i! j^(h-i) x_(j,i).          (2.2)
```

Modulo two, `3^j=1`.  Therefore the row in (2.2) is exactly the row in
(2.1) modulo two:

```text
q_h(0) congruent to (D^hP)(0,1) modulo 2.               (2.3)
```

The disk-small estimate and integrality force the right side to vanish as an
integer for every `h<T=N^(u-o(1))`.  Current `H=N^(rho+o(1))` has
`rho=33/50<u=27/20`, so (2.3) applies throughout the returned flag.  Every
`q_h` then has even constant coefficient, and its nonconstant terms are in
`(V)`.  This proves

```text
(q_0,...,q_(H-1)) subset (2,V).                         (2.4)
```

In particular, no integral Bezout combination of the actual returned tuple
equals one.  This is stronger than a probabilistic local-sieve failure: the
entire origin-filtered family occupies the bad fibre at the prime two.

## 3. Exact no-go for the residue `Z`

Let `e_Z` be the coefficient vector of `Z`.  Its origin-jet vector begins

```text
O_T e_Z=(0,1,0,...,0).                                  (3.1)
```

If `P=e_Z+M Q` and `P` belongs to the exact origin kernel, then

```text
0=O_T P=O_T e_Z+M O_T Q.                                (3.2)
```

The order-one coordinate says `0=1+M a` for an integer `a`, impossible for
every `M>1`.  This proves the no-go without singling out the prime two.

If `K` is any origin-kernel correction, then

```text
O_T(P+K)=O_TP.
```

Thus adding short kernel directions, using many such directions, or applying
Blichfeldt to their differences cannot alter (3.2).  A viable prescribed
residue would first have to lie in the image-compatible residue class of the
origin-jet map; `Z` does not.

## 4. What the inhomogeneous geometry would cost

Let `K_N` be a symmetric convex body in the coefficient space of dimension
`L`, let `Lambda=Z^L`, and let `e` be a prescribed residue.  The exact
translation problem is

```text
(e+M Lambda) intersect K_N != empty.                    (4.1)
```

After division by `M`, this is a lattice point in the translate

```text
-e/M + K_N/M,
```

and

```text
vol(K_N/M)=M^(-L) vol(K_N).                             (4.2)
```

Thus imposing one residue class costs exactly `L log M` in the volume ledger.
For a primorial `M=product_(p<=z)p`, `log M=(1+o(1))z`.  At the current scale

```text
L=N^(t0+t1+o(1))=N^(9/5+o(1)),
main coefficient-count logarithm=N^(14/5+o(1)).
```

Any `log M=N^(eta+o(1))` with `eta<1` gives loss exponent
`9/5+eta<14/5`.  The evaluation window and coefficient radius also shrink
by `M`, costing only `log M=o(N)`, hence much less than the critical
`N^u`.  Pure exponent accounting therefore does not rule out a compatible
residue class.

But Minkowski and Blichfeldt create homogeneous differences.  They do not
guarantee a point in every translate.  A sufficient route would control the
covering radius, for example through the last successive minimum:

```text
mu(K_N,Lambda) <= (L/2) lambda_L(K_N,Lambda).            (4.3)
```

The current affine-box theorem controls only `L-C` independent directions,
not `lambda_L`.  This gap is real.  Take a diagonal box in `R^L` whose first
`C` half-widths are less than one and whose other half-widths are arbitrarily
large.  It has arbitrarily large volume and `L-C` independent integral unit
vectors, but it misses the translate `e_1+M Z^L` when the first half-width is
less than one.  Near-full homogeneous rank and large volume do not imply
translated-coset coverage.

For the proposed residue `Z`, however, this geometric issue is secondary:
the exact equation (3.2) already says that the translate is disjoint from the
origin kernel before any norm bound is imposed.

## 5. The controlled-isogeny route that remains

For the unfiltered Roy--Hasse operator, the exact universal extraction row
returns

```text
d_H p_(0,0),                 d_H=(H-1)!,                (5.1)
```

and no smaller positive universal multiplier works.  For an exterior rank
`r` return, the corresponding multiplier is

```text
c_N=d_H^r.                                                (5.2)
```

At every prime `ell`, its valuation is exactly

```text
v_ell(c_N)=r sum_(a>=1) floor((H-1)/ell^a).              (5.3)
```

For `H>=3`, `v_2(d_H)>=1`, exactly as required by the obstruction (2.4).
There is no contradiction: the extraction returns an even controlled
multiple, not a unit.

With `r,H<=N^(rho+o(1))`,

```text
log c_N=r log((H-1)!)=N^(2rho+o(1)) log N,
2rho=33/25<27/20=u.                                     (5.4)
```

The extraction-row norm also has logarithm `O(H log H)`.  Therefore this
factor is quantitatively affordable.  It can be used in the *same*
Common--Roy product formula only after all of the following are proved:

1. The literal endpoint integer is `c_N C_N` (or has an explicitly identified
   divisor with the same valuations), rather than silently replacing the
   primitive integer `C_N` by a rationally associated object.
2. The extraction row, return map, and final evaluation are based maps on the
   same actual Roy object; no abstract isomorphic copy may change the finite
   divisor.
3. Formula (5.3) is entered at every finite place, and no later step divides
   by `c_N` or assumes it is a unit.
4. The factorial is charged once across Smith extraction, exterior return,
   and the product formula.  Separate per-face or per-stage charges are not
   allowed to be hidden.
5. If a torsion cone is used, the actual finite consumer is one cyclic image
   whose order divides `c_N`; the kernel must be proved invisible in the
   determinant line.  Exponent control alone does not bound a rank-growing
   torsion order.
6. The archimedean row height and the full wedge cost in (5.4) are both
   included, while the final smallness inequality retains a strict margin.
7. Multiplication by `c_N` preserves the same nonzero endpoint required by
   the product formula; no unit-ideal or primitive-normalization lemma is
   invoked afterward.

These conditions define a precise next target:

```text
OncePaidFactorialCommonRoyReturn.
```

If the downstream theorem genuinely requires a primitive constant, a unit
at two, or exact integral cancellation, the route is impossible.  If it only
requires a controlled nonzero integer and consumes its finite divisor once,
the factorial route remains viable at the current exponent scale.  Existing
common-bulk audits do not yet supply the required cyclic-consumer and kernel-
invisibility certificates, so this is conditional rather than a proof of the
literal endpoint.

## 6. Reproduction

Run:

```powershell
python computations/check_t4_prescribed_residue_roy_approximation.py
```

The checker verifies the exact mod-two origin/output row collision, the
origin jet of `Z`, the congruence no-go, a large-volume near-full-rank box
which misses a prescribed translate, the volume scaling, the factorial
valuation formula, and the strict current exponent inequality.
