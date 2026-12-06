# Integral terminal filtration and the consecutive Jacobi band

> **CORRECTION (Note 993).**  The model interval theorem below and the local
> boundary comparison do not by themselves identify the image of the actual
> envelope quotient with a `J_L`-invariant consecutive primary band.  A global
> filtered intertwiner with controlled integral and archimedean norms is still
> missing.  Therefore the maximum-slope corollary in this note is conditional.

## 1. Interval support on every residue string

Use the simultaneous residue/MCM bases of note 194.  Multiplication by the
common residue `eta` moves one step along a companion string, while the
selected preterminal rows satisfy the orthant condition of note 172.

### THEOREM 1.1 -- MODEL TERMINAL INTERVAL SUPPORT

Inside the algebraic `A_3` model, after taking character-projected Koszul
homology, the selected filtration intersects every coordinate-edge
companion string in an initial or final interval.  At terminal order the
quota rows form its initial endpoint segment.

### Proof

Theorem 2.1 of note 172 classifies every failure of interval closure under
an `eta` shift.  Such a failure is a single edge state at

```text
q=(2r+1)(2L+1)-1,                                            (1.1)
```

and it returns after the next shift.  Notes 196--197 identify the omitted
and returning states inside one character module and prove that the two
paths have the opposite Koszul signs and the same unit coefficient.  They
therefore cancel in character-projected homology.  There are no interior or
longer holes.

Thus the remaining **model** support on each companion string is an
interval.  Section 4 of note 172 writes the terminal quota explicitly as

```text
I=d_(Q_L), d_(Q_L)+2, d_(Q_L)+4,...,                         (1.2)
```

which is its endpoint segment. QED.

Transporting this model interval to the actual finite coefficient quotient
still requires `BOUNDARY z-TORSION SATURATION` from note 219.

## 2. Exact Smith form of the Bernstein change

Let `N=2L` and consider

```text
B_k(E)=(E-1)^k(E+1)^(N-k),       0<=k<=N.                    (2.1)
```

### THEOREM 2.1 -- BERNSTEIN SMITH FACTORS

The coefficient matrix from `(B_0,...,B_N)` to `(1,E,...,E^N)` has Smith
normal form

```text
diag(1,2,2^2,...,2^N).                                      (2.2)
```

### Proof

Translate by the integral unitriangular change `y=E+1`.  Then

```text
B_k=(y-2)^k y^(N-k)
   =sum_(h=0)^k binom(k,h)(-2)^h y^(N-h).                    (2.3)
```

With rows ordered by `y^(N-h)`, the matrix in (2.3) is

```text
diag(1,-2,(-2)^2,...,(-2)^N) P,                              (2.4)
```

where `P_(h,k)=binom(k,h)` is the upper Pascal matrix.  The matrix `P` is
integral unitriangular, hence unimodular.  This proves (2.2). QED.

For the tensor packet in two frequency variables, every successive Smith
factor contributed by this change has logarithmic height at most

```text
2N log 2=O(L).                                               (2.5)
```

The script `tools/verify-bernstein-smith.py` checks (2.2) directly.

### LEMMA 2.2 -- DIVIDED-POWER STIRLING UNIMODULARITY

After extracting the explicit source factor `k!`, the substitution from
the forward-difference packet `(exp(X)-1)^k` to divided Taylor powers is
integral unitriangular:

```text
(exp(X)-1)^k/k!
 =sum_(n>=k) S(n,k) X^n/n!,                                  (2.6)
```

where `S(n,k)` are Stirling numbers of the second kind.  Its inverse is the
signed first-kind Stirling matrix and is also integral unitriangular.

### Proof

Equation (2.6) is the exponential generating function defining `S(n,k)`.
It has diagonal coefficient `S(k,k)=1`.  The classical Stirling inversion
has integer entries, proving the assertion. QED.

The extracted `k!` factors are exactly part of the divided-power content
removed in notes 176 and 189; they are not a new denominator ledger.

## 3. Integral comparison with the edge Jacobi flag

### REDUCTION 3.1 -- INTEGRAL CONSECUTIVE-BAND IDENTIFICATION

Assume `BOUNDARY z-TORSION SATURATION`.  After removing the explicit
factorial and collision divisors of notes 176 and 189, the actual pointed
terminal row filtration is integrally triangularly equivalent to
consecutive primary intervals of `J_L`; the first quota class maps to a
cyclic endpoint.  The unsaturated diagonal factors have height `O(L)`.

### Proof

Use the following exact ledger.

1. The character-residue bases of note 194 turn every rectangle Koszul and
   companion arrow into a monomial matrix.  Theorem 1.1 makes the selected
   support an interval in each string.
2. Notes 196--197 show that the actual gauges transport the whole oriented
   square, not four independently normalized arrows.  Hence the interval
   comparison is triangular with the model incidence signs.
3. The coordinate-edge amplitude basis `B_r(t)` has determinant `+/-1` by
   note 146.  Note 147 identifies its transfer operator with `J_L` and its
   ordered spectrum with `0,1,...,L`.
4. Newton/binomial changes are integral unitriangular after divided-power
   normalization by Lemma 2.2.  Exponential factorials and frequency
   collision factors are precisely the saturated factors of notes 176 and
   189.
5. The only nonunit diagonal introduced by the tanh-to-exponential source
   change is the Bernstein packet.  Theorem 2.1 bounds each of its Smith
   quotients by (2.5).  The fixed `A_3` extension contributes only a
   field-dependent constant.
6. The rectangular Gorenstein pairing of note 204 identifies opposite
   parity flags, and the reflected comparison of note 215 carries this
   pairing to the conormal boundary.  Hence the first endpoint coordinate
   is not merely a cyclic vector: its dual is the endpoint moment
   functional in the Jacobi Gram matrix.

Finally, (1.2) maps the first quota row to the first coordinate of its
interval.  The edge eigenbasis is unimodular, so this is the cyclic endpoint
used in note 156.  All changes are therefore integral triangular after the
listed saturation, with remaining diagonal height `O(L)`. QED.

Thus `BOUNDARY z-TORSION SATURATION` implies `INTEGRAL
CONORMAL-TO-JACOBI GRAM IDENTIFICATION`; the Bernstein and lattice-height
parts of this implication are unconditional.

## 4. Pointed maximum slope

### COROLLARY 4.1 -- POINTED MAXIMUM-SLOPE BOUND

For the first surviving pointed quotient of note 191,

```text
widehat deg(F_S/F_(S-1))
 <=C_K[L log L+T log N+log(S+1)].                             (4.1)
```

### Proof

Theorem 3.1 identifies the quotient with one consecutive Jacobi Smith
factor, up to the already recorded center and anchor normalizations.  Note
195 gives

```text
d_s=(-2)^s s! L!/(L-s)!,       s<=L,                         (4.2)
```

and hence height `O(L log L)`.  The Bernstein correction is only `O(L)`.
The center, radial divided-power, and anchor bookkeeping gives the two
remaining terms in (4.1), exactly as in note 191. QED.

By the boundary saturation subsequently proved in notes 224--225, the
maximum-slope target and pointed Plucker bound are closed for the rank-two
terminal model.  The next step is the rank-two product-formula ledger.
For arity `m>=3`, an all-arity Koszul/conormal analogue is still required;
the four-state `A_3` comparison cannot be reused without that construction.

### Later resolution of the condition

Note 225 proves the local Koszul-fibre comparison by the explicit normal-map
determinant, and note 224 then proves boundary saturation by shifted graded
truncation.  Therefore the consecutive-band identification and pointed
maximum-slope bound in this note are unconditional for the rank-two model.
