# CommonRoy q=2 comparison operator and finite-period embedding audit

## Scope and verdict

This note starts only from the exact finite identity

\[
 F^{*}F=A^{*}A+W^{*}W,\qquad \operatorname{rank}W=10,
\]

already certified for the q=2 CommonRoy packet.  It constructs the smallest
real metric compensation, the associated rational positive comparison
projection, and a separate graph-projection embedding of the 32768-state
`PeriodFinite` permutation.  These are finite linear-algebra statements.  They
do not identify an analytic period map, a Rallis operator, a uniform family,
G1, or Schanuel's conjecture.

```text
MINIMAL REAL METRIC COMPENSATION DIMENSION              10
RATIONAL TEN-ROW STANDARD-EUCLIDEAN FACTOR              IMPOSSIBLE
FALSE-RELATION SUBSPACE                                 rank 2
WEIGHTED ROY COMPARISON PROJECTION                      CLOSED FINITELY
MINIMAL INTEGRAL CLEARING SCALAR                        2288515494
PERIODFINITE GRAPH-PROJECTION EMBEDDING                  CLOSED FINITELY
TWO SMITH 2-PRIMARY CHARGES                             REMAIN SEPARATE
ANALYTIC PERIOD/RALLIS IDENTIFICATION                    NOT CLAIMED
UNIFORM q,N / G1 / SCHANUEL                             OPEN
```

## 1. Exact ten-dimensional compensation

Let `A: Z^12 -> Z^24` be the changed-owner common path and let
`W: Z^12 -> Z^18` be the retained-row correction.  Exact arithmetic gives

\[
 F^{T}F=A^{T}A+W^{T}W,
 \qquad \operatorname{rank}(W)=10,
 \qquad \det(F^{T}F)=2288515494.
\]

Take the nonzero rows `R` of the deterministic row Hermite normal form of
`W`.  There is an integral `18 x 10` matrix `C` such that

\[
 W=CR,\qquad W^{T}W=R^{T}MR,\qquad M=C^{T}C.
\]

Here `R` is primitive, with Smith factors `1^10`, and

\[
M=\begin{pmatrix}
2&1&1&0&0&0&0&0&0&0\\
1&3&3&0&0&0&0&0&0&0\\
1&3&5&0&0&0&0&0&0&0\\
0&0&0&3&1&1&0&0&0&0\\
0&0&0&1&3&3&0&0&0&5\\
0&0&0&1&3&5&0&0&0&5\\
0&0&0&0&0&0&2&1&1&0\\
0&0&0&0&0&0&1&4&3&0\\
0&0&0&0&0&0&1&3&5&0\\
0&0&0&0&5&5&0&0&0&10
\end{pmatrix}.
\]

All leading principal minors are positive.  Moreover

\[
 \det M=1900=2^2\cdot5^2\cdot19,
 \qquad \operatorname{Smith}(M)=(1^8,10,190).
\]

Thus the endpoint `Z^24 direct-sum Z^10`, equipped with metric
`diag(I_24,M)`, is the minimal-dimensional real compensation.  Minimality is
immediate from `rank(W^T W)=10`.

## 2. Selected quotient and false relations

The correction has the exact primitive kernel

\[
 K=\ker W=\langle e_0+e_9,\ e_1+e_{10}\rangle.
\]

This rank-two lattice is invariant under the packet lowering.  It is the
finite model's **false-relation subspace**: these directions are invisible to
the metric correction, not proven relations among exponentials or periods.

Use the section

\[
 Q=(e_0,e_1,e_2,e_3,e_4,e_5,e_6,e_7,e_8,e_{11}).
\]

Then `[K Q]` is unimodular, so `Q` selects an integral model of `Z^12/K`.
The matrix `WQ` is primitive of rank ten and

\[
 \det((WQ)^T(WQ))=1900.
\]

This also gives a sharp rational obstruction.  If a rational `10 x 12`
standard-Euclidean factor `B` satisfied `B^T B=W^T W`, then `BQ` would be a
rational square matrix and

\[
1900=\det((BQ)^T(BQ))=\det(BQ)^2,
\]

which is impossible because 1900 is not a rational square.  A ten-dimensional
real factor exists by taking a positive square root of `M`; an integral factor
exists in 18 rows, namely the original `W`.  The obstruction is specifically
to simultaneously demanding **ten rows, standard Euclidean metric, and
rational coefficients**.

## 3. Weighted tight realization and comparison operator

Define

\[
 G=\binom{A}{R}: (\mathbb Q^{12},F^TF)
 \longrightarrow (\mathbb Q^{34},H),
 \qquad H=\operatorname{diag}(I_{24},M).
\]

Then `G^T H G=F^T F`.  With metric adjoint

\[
 G^*=(F^TF)^{-1}G^T H,
\]

one has

\[
G^*G=I_{12},\qquad P=GG^*,\qquad P^2=P,
\qquad P^T H=HP.
\]

Thus `G` is a weighted Parseval/tight embedding and `P` is the finite positive
comparison projection.  In ordinary real Euclidean coordinates this is the
usual tight embedding obtained by inserting `M^(1/2)` and `(F^TF)^(-1/2)`;
the preceding determinant argument explains why the minimal realization need
not be rational in those coordinates.

The exact least common denominator of `P` is

\[
c=2288515494=2\cdot3\cdot381419249.
\]

Consequently the candidate integral finite comparison operator

\[
 U=c\,GG^*=cP
\]

satisfies `U^2=cU`, is `H`-self-adjoint and positive, and has rank 12.  The
checker proves that `c` is the minimal positive integer clearing every entry
of this particular projection.  Its odd denominator is a new Gram-inversion
cost; it is not supplied by the two 2-primary gluing charges.

## 4. What can be paid once at 2

There are two different ledgers and they must not be conflated.

1. The Smith gluing ledger contains independent path and owner costs
   `(Z/2)^3` and `(Z/2)^2`.  Their determinant costs are 8 and 4.  They remain
   separate and each is used once in constructing `PeriodFinite`.
2. The rational projection ledger uses least common denominators.  The metric
   projection denominator has `v_2(c)=1`; the graph projection below has
   denominator 2.  A single even scalar `c` clears both direct-sum blocks,
   because direct sums take an lcm rather than a product.

So one factor 2 can clear both **projection denominators once**, but it does
not merge, erase, or repay the two independent Smith-index charges.  The odd
factor `3*381419249` remains entirely outside the 2-primary budget.

## 5. Embedding the 32768-state finite period map

Let `Pi` denote the already checked permutation matrix of `PeriodFinite` on
`V=Q^32768`.  It is orthogonal.  Its graph inclusion and graph projection are

\[
 Jx=\binom{x}{\Pi x},\qquad
 P_{\Pi}=\frac12JJ^T
 =\frac12\begin{pmatrix}I&\Pi^T\\\Pi&I\end{pmatrix}.
\]

Then `P_Pi` is a positive orthogonal projection of rank 32768 on
`V direct-sum V`, and its lower-left block recovers the finite permutation:
`2(P_Pi)_{21}=Pi`.  Its exact denominator is 2.

The single direct-sum positive projection

\[
 P_{\mathrm{total}}=P\oplus P_{\Pi}
\]

acts on dimension `34+65536=65570` and has rank `12+32768=32780`.
Because `c` is even, `U_total=c P_total` is integral and satisfies
`U_total^2=c U_total`.  The checker verifies the local 8-state graph identity
exactly and the fivefold permutation combinatorics without materializing a
65536-square dense matrix.

This is an embedding by an orthogonal direct summand.  It deliberately adds
no coupling theorem between `PeriodFinite` and the CommonRoy metric block.
In particular it is not an analytic period operator, a Rallis formula, a
nonvanishing theorem, or evidence that the required uniform comparison has
already been proved.

## 6. Exact boundary

What is now finite and exact:

- the rank-ten compensation and its integral weighted metric;
- the selected primitive quotient and rank-two invisible kernel;
- the weighted tight embedding `G`, projection `P`, and integral scaled
  operator `U`;
- the minimal denominator of `P` and the rational ten-row obstruction;
- the graph-projection embedding of the finite 32768-state permutation;
- the separation between Smith costs and projection denominators.

What remains open:

- a natural analytic operator replacing the orthogonal direct sum;
- a Rallis/period interpretation and a nonvanishing theorem;
- bounds uniform in the actual parameters `q,N`;
- the G1 transcendence bridge and Schanuel's conjecture.

## Reproduction

Run:

```powershell
python computations/check_commonroy_q2_comparison_operator_period_embedding.py
```

All matrix identities, ranks, Smith factors, determinants, denominators,
permutation cardinalities, and status-boundary tokens above are asserted by
the checker.
