# Note 1527. A short central Pascal block generates the tested primitive Bockstein rows

## 1. The integral column frame

Fix a high Ferrers fibre (v).  Its surviving (K)-exponents are a
consecutive interval

\[
q_0,q_0+1,\ldots,q_0+a-1.
\]

Use the Hasse-evaluation matrix at (K=1)

\[
E_v(i,j)=\binom{q_0+j}{i},\qquad 0\le i,j<a.
\]

Its determinant is (1): successive column differences reduce it to the
unit lower Pascal matrix.  Hence (E_v^{-1}\in\operatorname{GL}_a(\mathbf Z)).
Taking the block sum over (v) gives a prime-independent unimodular column
frame (P_D).  This is stronger than choosing a coordinate minor and does
not introduce any denominator or exceptional prime.

Let (\overline C_{D,T}) be the exact integral first-Bockstein top matrix
after clearing its common denominator and dividing row (r) by the complete
forced content

\[
M_{T,r}^{>D}=\prod_{\substack{p>D\\pr<T}}p.
\]

The transformed matrix is

\[
\widetilde C_{D,T}=\overline C_{D,T}P_D.
\]

## 2. Exact finite result

At

\[
h=\lceil D^{2/3}\rceil+1,\qquad T=\tau_D-h,
\]

exact Smith calculations were performed for every (5\le D\le26).  In
every case a prefix of the transformed central fibre (v=0) already has
full row rank and (D)-smooth determinantal divisor.  Equivalently, its
column lattice is a direct summand after base change to

\[
A_D=\mathbf Z[1/D!].
\]

If (R) is the number of primitive normal rows, the shortest successful
prefix has width (R+1) for all tested (D), except

\[
D=21,qquad R=5,qquad \text{width}=7=R+2.
\]

For (D=21), the first six columns have residual determinantal index (23),
while the seventh column removes it.  Thus the extra column is not numerical
noise: it resolves a genuine resonance at the first prime (23>D).

The complete central block is primitive over (A_D) in every tested degree.
The calculation through (D=26) includes matrices as large as (6\times68)
and central blocks of width ten.

## 3. Why this is more informative than a common minor

Already at (D=5), no single transformed coordinate column is an
(A_D)-unit pivot, while the first two columns together have Smith invariant
(120), a unit in (A_5).  Hence the correct object is a rectangular Bezout
block, not a distinguished coordinate determinant.  This explains why the
fixed-coordinate search of Note 1519 can fail even when the primitive module
is split.

The Pascal frame is canonical and integral, so the remaining all-degree
question is now narrow:

> Prove that the first (R+O(1)) columns of the Pascal--Newton boundary
> staircase generate the primitive normal rows over (A_D), allowing the
> staircase to continue into (v=1,2,\ldots) once the central fibre is too
> short.

Such a theorem would give a concrete non-coordinate right inverse compatible
with the filtered (G_v) quotient of Note 1525.

## 4. Scope and remaining height issue

This note is an exact finite certificate, not an all-(D) proof.  In
particular, the central fibre cannot be the whole asymptotic argument once
the row count exceeds its width.  The staircase must then cross Newton
fibres, where compatibility with the monic (G_v) recursion has to be
proved.

Although (P_D) itself has controlled binomial coefficient growth, Smith
primitivity only asserts existence of Bezout combinations.  A uniform bound
for the height of those combinations has not yet been derived.  Both the
all-(D) unit ideal and its height-controlled right inverse remain necessary
before the Rees/Spencer and Ax--Schanuel stages.

`tools/analyze-exact-pascal-boundary-staircase.py` constructs the exact
integer frame and reports the shortest primitive prefix and its Smith
invariants.
