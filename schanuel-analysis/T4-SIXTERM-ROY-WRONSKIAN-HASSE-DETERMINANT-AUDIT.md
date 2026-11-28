# T4 six-term Roy--Wronskian Hasse determinant and scalar-descent audit

Date: 2026-11-27

> **Synchronized-depth refinement.**  The downstream assembly now takes
> `h=B_N=floor(N^(3/5))`, rather than the former maximal test depth
> `N^(33/50+o(1))`.  At this synchronized depth the factorial exponent is
> `6/5<27/20`, with margin `3/20`.  The determinant-line descent and its
> unique adjacent weight-one quotient are audited in
> `T4-SIXTERM-WRONSKIAN-DETERMINANT-LINE-COMMONROY-DESCENT-NOGO.md`.

## 0. Verdict

One selected Waldschmidt--Roy polynomial can produce a genuine growing
small determinant, but only in the **actual orbit-derivative direction**.
It does not by itself produce the arithmetic descent required by the
current `TSym`/Common--Roy endpoint.

Let

```text
D = partial_Z + W partial_W,
z_0 = (Z_0,W_0),
q = D^a P_N,
r = h+1,
```

and suppose `q(z_0) != 0`.  Use the `r` rows
`ev_(z_0) D^i`, `0<=i<r`, and the `r` columns

```text
q, Zq, ..., Z^(r-1)q.                                  (0.1)
```

Since `D Z=1`, their exact Wronskian is

```text
det (D^i(Z^j q)(z_0))_(0<=i,j<r)
  = (product_(j=0)^(r-1) j!) q(z_0)^r.                 (0.2)
```

After analytic divided-row normalization `D^i/i!`, the determinant is
exactly `q(z_0)^r`.  Thus, provided the Roy halo contains
`a,...,a+h`, all matrix entries are Roy-small and (0.2) is nonzero.  At
`h=N^(33/50+o(1))`, its factorial cost has exponent `33/25`, below
`u=27/20` by `3/100`, while its negative logarithm has main scale
`N^(u+33/50+o(1))`.

This is a strict positive result: one does not need `h+1` independently
selected auxiliary polynomials for analytic determinant smallness.
Coordinate multiples of one nonzero small jet suffice.

It does **not** close the requested Common--Roy attachment:

1. the rows in (0.2) are the true orbit rows `D^i`, whereas the integral
   vector endpoint uses production-coefficient rows
   `lambda_3 partial_T^[i]`; no based comparison identifies them;
2. `D^i/i!` is an analytic normalization, not an integral Hasse--Schmidt
   action on the Roy coefficient lattice at primes `<=h`;
3. `D` is generally non-tangent to the assumed relation, so these rows do
   not descend through the relation/conormal totalization;
4. (0.2) descends analytically to `q(z_0)^r`, not to the positive integer
   `a_N` generating the primitive Common--Roy constant line;
5. applying the old rank-one scalar projection to every column has zero
   `r`th exterior power for `r>1`.

Accordingly the exact status is

```text
SAME_P_ROY_WRONSKIAN_DETERMINANT:          PROVED
SAME_P_ENTRYWISE_ROY_SMALLNESS:            PROVED WITH HALO a+h<=T0
ANALYTIC_NONVANISHING:                     CONDITIONAL ON q(z_0)!=0
FACTORIAL_COST_AT_CURRENT_SCALE:           SUBCRITICAL
PRODUCTION_HASSE_ROW_IDENTIFICATION:        OPEN / DIFFERENT OPERATOR
ARBITRARY_RELATION_TOTALIZATION:            OPEN
OLD_SCALAR_LINE_TOP_EXTERIOR_DESCENT:       IMPOSSIBLE FOR r>1
DESCENT_TO_THE_INTEGER a_N:                OPEN
COMMONROY_VECTOR_DETERMINANT_ATTACHMENT:    OPEN
SCHANUEL_PROVED:                            FALSE
```

## 1. Exact Wronskian identity

Let `A` be a characteristic-zero differential ring, let `D` be a
derivation, and assume `D x=1`.  For any `q in A`, Leibniz gives

```text
D^i(x^j q)
 = sum_(k=0)^min(i,j)
     binom(i,k) (j)_k x^(j-k) D^(i-k)q.               (1.1)
```

Replace the columns `(q,xq,...,x^(r-1)q)` by the centered columns

```text
q,(x-x_0)q,...,(x-x_0)^(r-1)q.                       (1.2)
```

The change is unitriangular over the evaluation field, hence has
determinant one.  At `x=x_0`, the matrix of ordinary derivatives of (1.2)
is lower triangular.  Its `j`th diagonal entry is `j! q(x_0)`.  This proves
(0.2).  Dividing row `i` by `i!` cancels the same product and gives

```text
det ((D^i/i!)(x^j q)(x_0)) = q(x_0)^r.                (1.3)
```

The proof uses no generic-position hypothesis and no independence between
different auxiliary polynomials.  It also shows why merely taking the
Krylov columns `q,Dq,...` is insufficient: for `q=exp(lambda z)`, the
matrix `D^(i+j)q` has rank one.  Coordinate multiplication, not repeated
differentiation alone, is the essential confluent operation.

## 2. Roy smallness and exact asymptotic price

Roy's hypothesis gives, on the full declared orbit box,

```text
|D^k P_N(z_0)| <= exp(-N^u),       0<=k<=T0.           (2.1)
```

For `q=D^aP_N`, every entry in (0.2) is a linear combination of the jets
`D^(a+i-k)P_N(z_0)` with `0<=i<r`.  Therefore `a+h<=T0` implies

```text
|D^i(Z^j q)(z_0)|
 <= exp(-N^u) sum_(k<=min(i,j))
      binom(i,k)(j)_k max(1,|Z_0|)^j
 <= exp(-N^u+O(r log(N+r+2))).                        (2.2)
```

The `N` in the last error term allows orbit nodes
`|Z_0|=N^(s1+o(1))`; at a fixed node it can be replaced by `r`.

This is direct use of Roy's controlled invariant jets.  Cauchy's estimate
is not needed.  If instead one starts from a uniform small-disc bound for
one holomorphic function, Cauchy gives the analogous divided-derivative
bound; a small value at the center alone does not.

Taking determinants entrywise would give the valid but weaker Hadamard
estimate

```text
log |det| <= -r N^u + O(r^2 log(N+r+2)).               (2.3)
```

The exact identity (0.2) gives the same scale.  With

```text
rho=33/50,       u=27/20,
```

the positive factorial term has power `2rho=33/25`; the negative term has
power `u+rho=201/100`.  In particular

```text
2rho=33/25 < 27/20=u,       u-2rho=3/100.             (2.4)
```

The columns (0.1) increase the additive degree by at most `h`.  Since
`rho<t0` in the current Roy tuple, this is asymptotically a lower-order
collar.  A literal endpoint theorem must nevertheless allocate that collar;
exponent compatibility does not alter a hard finite cutoff.

## 3. Why these are not the current integral Hasse rows

There are three distinct constructions:

```text
orbit Wronskian:       ev_(z_0) D^i on Z^j D^aP_N;
production Hasse:      lambda_3 partial_T^[i] on E_j;
eta theta dual:        Sym^h(L^*) on TSym^h(L).
```

The first line now has determinant smallness and conditional nonvanishing.
The second is the integral unitriangular matrix
`binom(j,i)3^(j-i)`.  The third pulls back by `TSym^h(C)^T`.  Equality of
their ranks does not identify their rows or columns.

Ordinary divided derivatives `D^i/i!` are also not an integral repair.
On the monomial `W^b` they have coefficient `b^i/i!`, which need not be an
integer.  One can build integral Hasse operators from polynomial formal
motions, but the exponential flow of `D` uses `exp(t)` and reintroduces the
same factorial denominators.  An integral comparison must therefore own
its small-prime index; it cannot silently relabel (1.3) as the integral
production-Hasse packet.

There is a second exact obstruction.  For the prototype relation

```text
p=V-U^2,       D=partial_U+V partial_V,
```

one has

```text
(Dp)(3,9)=3 != 0.                                     (3.1)
```

Thus `D` does not induce a derivation on the relation quotient.  The
Wronskian rows require a dual conormal/four-face completion before they can
act on the literal arbitrary-relation endpoint.

## 4. Scalar descent: what is proved and what is impossible

Equation (0.2) provides a nonzero **complex analytic scalar** whenever
`q(z_0)!=0`.  It is even a pure power of the original selected jet, up to
the explicit factorial.  This is useful because it avoids cancellation in
the determinant.

It is not the Common--Roy arithmetic scalar.  That scalar is the positive
integer `a_N` defined by

```text
im(Q_N -> Z*1)=a_N Z,
ev_(z_0)(q_N)=a_N.                                    (4.1)
```

For logarithmic evaluation points, `q(z_0)` is not known to be algebraic.
There is therefore no field norm of `q(z_0)^r` to `Q`.  Even in a genuinely
algebraic variant, a norm estimate would require smallness at every
embedding and denominator/height control; a trace can vanish.

Nor can one descend the vector determinant by applying the old scalar row
coordinatewise.  If

```text
pi: V -> Z,       rank(V)=r>1,
```

then

```text
Lambda^r(pi): Lambda^r(V) -> Lambda^r(Z)=0.            (4.2)
```

This is a categorical zero, not a missing estimate.  A nonzero descent
requires a new orientation functional on the determinant line
`Lambda^r(V)`, followed by a proved comparison of that orientation with
the primitive constant certificate (4.1).  The primitive projection to the
zeroth Hasse coordinate proves only that the vector endpoint contains the
old line; it does not supply this determinant-line comparison.

Finally, nonvanishing of `a_N` implies that at least one raw summand in its
evaluation identity is nonzero only after that identity is known on the
same saturated endpoint.  It does not canonically select a jet `q` before
the missing Common--Roy comparison, and it does not identify
`q(z_0)^r` with `a_N` or `a_N^r`.

## 5. Minimal remaining theorem

The Wronskian result reduces the analytic part of the missing theorem to a
typed attachment problem.  A sufficient statement would construct, on the
same selected `P_N` and the same relation prime, a based map which:

1. carries the multiplier flag `(Z^jD^aP_N)_(0<=j<=h)` to the integral
   production/eta `TSym` flag with subcritical comparison and inverse;
2. completes the orbit rows across all relation, conormal, Spencer and
   four-face differentials;
3. identifies their determinant line with the orientation of
   `J_h TSym^h(C)`, including the `I_21` and lower-filtration terms;
4. sends the nonzero Wronskian orientation to a nonzero multiple of the
   same primitive integer certificate `a_N`, with every finite and
   archimedean cost owned once.

No additional simultaneous-auxiliary-polynomial theorem is needed if this
attachment exists.  Conversely, (0.2) alone cannot replace any of these
four typed requirements.

## 6. Reproduction

Run

```text
python computations/check_t4_sixterm_roy_wronskian_hasse_determinant.py
```

The checker verifies the Wronskian identity symbolically through rank six,
the divided-row cancellation, the rank-one Krylov counterexample, the
rank-one scalar exterior obstruction, the non-tangent relation witness and
the exact exponent margins.
