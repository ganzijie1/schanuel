# CommonRoy q=2 finite-period coupled comparison audit

## Verdict

The earlier orthogonal direct sum can be upgraded to a genuinely coupled
finite comparison identity.  The coupling uses ten explicit Walsh windows of
the 32768-state `PeriodFinite` model: two mod-four characters in each of its
five local blocks.  The old rank-ten metric correction is exactly the Gram
metric on this period-test window.

```text
COMMONROY/PERIODFINITE SAME COMPARISON IDENTITY          CLOSED FINITELY
NONTRIVIAL OFF-DIAGONAL COUPLING RANK                    10
PERIOD TEST KERNEL                                      rank 2 EXACT
FIVE-BLOCK MOD-4 WALSH WINDOW                           CLOSED
WINDOW LOWERING MOD 2                                   ZERO
INTEGRAL DESCENT / POSITIVE-PROJECTION COMMUTATOR RANK   6
COMMUTING COMPRESSED LOWERING DENOMINATOR                381419249
ANALYTIC RALLIS / UNIFORM q,N / G1 / SCHANUEL           OPEN
```

This is a finite algebraic prototype.  It is not called an analytic period or
Rallis operator.

## 1. The ten period windows

For one local block write the transversal coordinate as

\[
(x,y)\in\{0,1\}\times\mathbb Z/4\mathbb Z
\]

and the admissible endpoint as

\[
(u,v)=(x+y,x-y),\qquad u\equiv v\pmod 2.
\]

Use the two source characters

\[
 a(x,y)=(-1)^x,\qquad b(x,y)=(-1)^y.
\]

On admissible endpoints these become

\[
 a'(u,v)=(-1)^{(u+v)/2},\qquad
 b'(u,v)=(-1)^{(u-v)/2}.
\]

The exact local permutation sends `a,b` to `a',b'`.  For each of the five
blocks, tensor one of these characters with constants on the other four
blocks.  This gives ten integral Walsh vectors `L` in the 32768-dimensional
source function space.  If `Pi` is `PeriodFinite`, their endpoint partners are
`Pi L`, and

\[
L^TL=32768 I_{10}.
\]

Thus the window is neither an arbitrary set of ten states nor a relabelled
copy of the CommonRoy source.  It directly tests the five mod-four gluing
blocks, two characters per block.

## 2. Period metric and the same comparison identity

Let `R: Z^12 -> Z^10` and the positive integral metric `M` be the exact
factorization from the preceding audit:

\[
W^TW=R^TMR,\qquad \det M=1900.
\]

Put a rational positive metric on the source period space whose restriction
to the Walsh window satisfies

\[
L^T H_s L=M/2,
\]

and use `H_t=Pi H_s Pi^T` on the endpoint period space.  One explicit positive
extension is

\[
H_s={LML^T\over2\,32768^2}
 +{1\over2\,32768}\left(I-{LL^T\over32768}\right).
\]

Consequently `Pi` is an isometry from the source metric to the endpoint
metric, and the graph vectors

\[
J Lz=\binom{Lz}{\Pi Lz}
\]

have Gram matrix `M`.  The period test component of the comparison glue is
therefore `JLR`.

In graph-window coordinates the whole statement is simply

\[
\mathcal G=\binom{A}{R},\qquad
H=\operatorname{diag}(I_{24},M),
\]

and the exact identity is

\[
\mathcal G^T H\mathcal G
=A^TA+R^TMR
=F^TF.
\]

This is the promised upgrade: the metric-correction summand is now the active
test window of `PeriodFinite`, not an unrelated ten-dimensional direct-sum
placeholder.

## 3. Nontrivial positive coupling

Let

\[
\mathcal G^*=(F^TF)^{-1}\mathcal G^TH,
\qquad P_c=\mathcal G\mathcal G^*.
\]

Then `P_c` is an `H`-positive rank-12 projection.  Its off-diagonal block from
the period window to the CommonRoy endpoint is

\[
X=A(F^TF)^{-1}R^TM.
\]

Exact calculation gives

\[
\operatorname{rank}X=10,
\qquad \operatorname{denom}(X)=2288515494.
\]

The reverse block also has rank ten.  Hence this projection is not block
diagonal, and all ten compensated directions participate in the coupling.

The denominator factors as

\[
2288515494=2\cdot3\cdot381419249.
\]

For this exact Gram-orthogonal coupling, the large odd factor is unavoidable:
it is the exact least common denominator of the displayed block `X`.  This is
a statement about this canonical finite projection, not a theorem excluding
every conceivable nonorthogonal comparison construction.

## 4. Exact false-kernel matching

The period test map is `R`, and

\[
\ker R=\langle e_0+e_9,\ e_1+e_{10}\rangle.
\]

Therefore its zero space is exactly the previously isolated rank-two
false-relation subspace.  There is no larger accidental kernel.  Meanwhile

\[
\operatorname{rank}(A|_{\ker R})=2.
\]

Thus the CommonRoy path detects both directions that are invisible to the
period window, and the full glue `G_c` remains injective.  This is only a
finite relation-space statement; it does not turn those vectors into actual
relations among exponentials.

## 5. Lowering and exchange compatibility

The lowering descends to a unique integral operator `S` on the ten window
coefficients:

\[
SR=RT.
\]

It has

\[
\operatorname{rank}S=2,\qquad S^2=0,
\qquad \operatorname{Smith}(S)=(2,4),
\qquad S\equiv0\pmod2.
\]

Define the source-window action by `Omega L=L S` and the endpoint action by
`Omega_t(Pi L)=Pi L S`.  Then

\[
\Pi\Omega=\Omega_t\Pi
\]

on the active ten-dimensional window.  This simultaneously gives:

- exact PeriodFinite exchange of source and endpoint tests;
- lowering descent `SR=RT`;
- five-block window compatibility;
- zero lowering action on the mod-two defect quotient, agreeing with the
  earlier mod-four audit.

## 6. The remaining commuting-versus-integral obstruction

There is an integral block endpoint lowering

\[
D_0=\operatorname{diag}(D_A,S),\qquad
D_0\mathcal G=\mathcal G T.
\]

It respects descent, but does not commute with the positive comparison
projection:

\[
\operatorname{rank}[D_0,P_c]=6.
\]

The canonical zero-complement compression

\[
\widehat D=\mathcal G T\mathcal G^*
\]

does commute exactly:

\[
P_c\widehat D=\widehat D P_c=\widehat D,
\qquad \widehat D\mathcal G=\mathcal G T,
\qquad \widehat D^3=0.
\]

However its exact denominator is the odd number

\[
381419249.
\]

So the finite prototype exposes a precise tradeoff: the obvious descended
lowering is integral but leaks across the orthogonal comparison splitting in
rank six; the canonical commuting compression removes the leakage but incurs
a large odd Gram-inversion denominator.  The checker does not claim this is a
universal impossibility theorem for every possible complement extension.

## 7. Full finite-period completion

The ten active Walsh graph directions can be completed by the orthogonal
complement of their span inside the full 32768-dimensional PeriodFinite graph.
The complement remains an uncoupled identity summand, while the active window
retains the rank-ten off-diagonal block above.

In the ambient CommonRoy-plus-source/endpoint period space this gives:

\[
\dim E_{full}=24+2\cdot32768=65560,
\]

and the completed positive projection has rank

\[
12+(32768-10)=32770.
\]

Unlike the previous completely orthogonal direct sum, this full operator has
a nonzero rank-ten CommonRoy/period block.  Only the ten mod-four Walsh windows
are active in that coupling; no claim is made that the other 32758 period
directions already have an analytic CommonRoy interpretation.

## 8. Boundary

Closed in this finite model:

- a same-object comparison identity coupling CommonRoy and PeriodFinite;
- an explicit rank-ten off-diagonal positive-projection block;
- exact matching of the period-test kernel with the false kernel;
- exchange, window, lowering, and mod-two compatibility;
- a full PeriodFinite completion retaining the active coupling;
- an exact rank-six integral commutator and odd denominator for the canonical
  commuting compression.

Still open:

- removal or conceptual ownership of the odd denominator in a family;
- a natural analytic coupling rather than a finite Walsh-window model;
- analytic period/Rallis nonvanishing;
- uniformity in `q,N`, G1, and Schanuel.

## Reproduction

```powershell
python computations/check_commonroy_q2_finite_period_coupled_comparison.py
```
