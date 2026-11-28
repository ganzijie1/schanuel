# Two-dimensional oversampled Roy border-relation audit

Date: 2026-11-28

## 0. Verdict

Let

```text
D=partial_Z+W partial_W,
S_U F(Z,W)=F(Z+U,2W).
```

The two operators commute, and the Roy columns are

```text
q_(m,k)=ev_(Z=V,W=3)(S_U^m D^k P).                  (0.1)
```

There is an exact integer border-return operator for every bidegree
`(A,B)` polynomial.  For a partition
`{1,...,B}=J_D disjoint_union J_S`, put

```text
F_(J_D,J_S)(S,D)
 =D^A product_(j in J_D)(D-j)^(A+1)
      product_(j in J_S)(S-2^j)^(A+1).              (0.2)
```

It has support inside the rectangle

```text
0<=m<=(A+1)|J_S|,
0<=k<=A+(A+1)|J_D|,                                 (0.3)
```

and sends `P` exactly to the constant

```text
A! p_(A,0)
 product_(j in J_D)(-j)^(A+1)
 product_(j in J_S)(1-2^j)^(A+1).                  (0.4)
```

Thus (0.2) is a rigorous saturated-kernel vector whenever `p_(A,0)!=0`.
It does not fit the active Roy rectangle.  More importantly, this is not a
defect of the product construction: a universal commuting-shift polynomial
must obey a strict fat-point lower bound.

If `deg_S F<=M<=A`, `deg_D F<=K`, and `F(S,D)` annihilates every
`Z^iW^j`, `0<=i<=A`, `1<=j<=B`, after Roy evaluation, then either `F=0` or

```text
K >= B(A+1-M).                                      (0.5)
```

For the active tuple

```text
A=N^(6/5+o(1)), B=N^(1/2+o(1)),
M=N^(3/5+o(1)), K=N^(49/40+o(1)), u=13/10,          (0.6)
```

one has `MK=N^(73/40)>AB=N^(17/10)`, but the right side of
(0.5) has exponent `17/10`, far above `K`.  Hence two-dimensional column
oversampling does **not** produce a universal border relation inside the
actual rectangle.

An actual fixed-`P` relation still exists when the deleted-row matrix has
the asserted rank surplus, but it must exploit the coefficients or special
factorization of that `P`.  Its integral return is exactly the still-open
Smith invariant; generic border-basis existence does not bound it.

```text
COMMUTING_SHIFT_DERIVATION:                         PROVED
EXACT_UNIVERSAL_RETURN_OUTSIDE_ACTIVE_RECTANGLE:    PROVED
MK_GREATER_THAN_COEFFICIENT_COUNT_SUFFICES:         FALSE
UNIVERSAL_BORDER_RELATION_IN_ACTIVE_RECTANGLE:      IMPOSSIBLE
P_DEPENDENT_SHORT_RETURN_RELATION:                  OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. Joint functional calculus

On the spectral summand `W^j f(Z)`, introduce `t=partial_Z`.  The commuting
operators act as

```text
D=j+t,
S_U=2^j exp(Ut).                                    (1.1)
```

Therefore, for `F in Q[s,d]`,

```text
ev F(S_U,D)(W^j f)
 =3^j F(2^j exp(Ut),j+t) f(V).                      (1.2)
```

The coefficient of `t^r` in (1.2) is a polynomial in `U`.  Triangularly in
the `U`-degree, its coefficients are the mixed partial derivatives

```text
partial_s^a partial_d^b F(2^j,j),  a+b<=r.          (1.3)
```

Consequently (1.2) vanishes for every polynomial `f` of degree at most `A`
if and only if

```text
F belongs to (s-2^j,d-j)^(A+1).                     (1.4)
```

The curve quotient does not weaken this statement: the powers of `U` which
occur up to the relevant cutoff remain linearly independent on the fixed
one-dimensional monic curve.

## 2. Fat-point rectangle obstruction

Write

```text
F(s,d)=sum_(a=0)^M s^a f_a(d),  deg f_a<=K.          (2.1)
```

Assume (1.4) for every `j=1,...,B` and `M<=A`.  Apply
`partial_s^M partial_d^b` for `0<=b<=A-M`.  Since

```text
partial_s^M F=M! f_M(d),                             (2.2)
```

the polynomial `f_M` has a zero of multiplicity at least `A+1-M` at each
of the `B` distinct integers `1,...,B`.  If

```text
K < B(A+1-M),                                       (2.3)
```

then `f_M=0`.  Descending through `f_(M-1),...,f_0` gives successively even
larger required multiplicities, so every coefficient is zero.  This proves
(0.5).

The proof is integral and does not use a generic-position assumption.  It
also explains the failed area count: `MK` counts coefficients, while the
same node-shift degree `M` must service an `A+1`-deep infinitesimal
neighborhood at every spectral point.

For a finite exact example take

```text
(A,B,M,K)=(4,2,2,5).                                 (2.4)
```

The rectangle contains `18` monomials, more than the naive coefficient
count `(A+1)(B+1)=15`, but (2.3) reads `5<6`; hence the only universal
annihilator is zero.  The exact fat-point derivative matrix has rank `18`.

## 3. Exact split return and its cost

For a mode `W^j f(Z)`, either factor assigned to `j` in (0.2) kills it:

```text
(D-j)^(A+1)(W^j f)=W^j partial_Z^(A+1)f=0,
(S_U-2^j)^(A+1)(W^j f)
 =2^(j(A+1)) W^j (exp(U partial_Z)-1)^(A+1)f=0.      (3.1)
```

On the `j=0` summand, `D^A` kills all lower `Z` degrees and sends
`p_(A,0)Z^A` to `A!p_(A,0)`.  Every remaining factor then acts on a
constant by its scalar value, proving (0.4).

This construction makes the support obstruction visible.  A spectral mode
costs `A+1` units in either the `S` or `D` direction.  Under (0.6), `M<A+1`,
so no mode can be assigned to `S`; the derivative surplus can service only
`o(B)` modes.  The full product cannot fit.

Even outside the active rectangle, assigning every mode to `D` gives

```text
log |return|
 <=log|p_(A,0)|+O(A log A+AB log(B+1)),              (3.2)
```

whose structural exponent is `17/10`, above `u=13/10`.  Assigning modes to
`S` is worse because

```text
sum_(j<=B) log(2^j-1)=Theta(B^2).                    (3.3)
```

For the candidate costs mentioned in the finite-Smith program,

```text
A log A: exponent 6/5 < u,
BM:      exponent 11/10 < u,
BK:      exponent 69/40 > u.                        (3.4)
```

Thus only a return bound of `O(A log A+BM)` would be useful on this tuple;
an `O(BK)` bound is already supercritical.

## 4. What oversampling still supplies

For the actual fixed polynomial `P`, the conditions from different input
monomials are no longer independent: only their one coefficient-weighted
combination must vanish.  A `P`-dependent vector may therefore exist well
inside the forbidden universal rectangle.  If it is an exact relation in
the deleted-row matrix and has return `T_N!=0`, the kernel-return lemma gives

```text
a_N | T_N.                                           (4.1)
```

But a rational border basis for the cyclic `(S,D)` module only proves that
some relation exists.  Clearing its denominators reproduces the finite
Smith/content invariant, so it cannot be used as its own height bound.

The next viable theorem must add one of the following genuinely
`P`-dependent inputs:

1. a factorization or approximate gcd of the spectral pieces `P_j(Z)`;
2. a primitive subresultant relation whose determinant content cancels;
3. Roy smallness forcing a low-height recurrence in the cyclic module;
4. a Hasse--Smith lifting theorem which constructs the same relation
   prime-by-prime with uniformly bounded depth.

The bare inequality `MK>R` supplies none of these.

## 5. Reproduction

Run

```powershell
python computations/check_two_dimensional_oversampled_roy_border_relation.py
```

The checker uses only small exact matrices.  It verifies commutation,
formula (0.4), the fat-point rank in (2.4), the coefficient-count
oversampling, and every exponent comparison in (0.6) and (3.4).
