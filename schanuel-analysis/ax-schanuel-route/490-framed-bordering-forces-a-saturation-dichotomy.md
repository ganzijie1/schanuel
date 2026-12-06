# Framed bordering forces a saturation dichotomy

## Status

`THEOREM` in commutative linear algebra. `APPLICATION` to coupling the theta
reservoir with `F_i=y_i exp(-x_i)-1`.

## 1. Two borderings

Let `R` be a domain and let

\[
 T:R^m\longrightarrow R^r\quad(m\ge r)                         \tag{1.1}
\]

have full rank. Write `I_r(T)` for its maximal-minor ideal. If one merely
adds a framed column,

\[
 A=[T\mid v]:R^{m+1}\longrightarrow R^r,                       \tag{1.2}
\]

then every maximal minor of `T` remains a maximal minor of `A`, so

\[
 I_r(T)\subseteq I_r(A).                                       \tag{1.3}
\]

In particular, a unit theta minor cannot be forced to contain a residual
scalar `f` by adding columns.

If instead the residual direction is compulsory,

\[
 B=\begin{pmatrix}T&0\\u&f\end{pmatrix}:
 R^{m+1}\longrightarrow R^{r+1},                               \tag{1.4}
\]

expansion along the final column gives the exact identity

\[
 I_{r+1}(B)=fI_r(T).                                            \tag{1.5}
\]

Thus completion keeps theta minors which bypass `f`, whereas compulsory
bordering remembers `f`.

## 2. Saturating the theta source

At a height-one prime with uniformizer `pi`, Smith form writes

\[
 T\sim\operatorname{diag}(\pi^{a_1},\ldots,\pi^{a_r}).         \tag{2.1}
\]

After replacing the source by the saturated image lattice and choosing its
own basis, the theta map has unit determinant. Therefore

\[
 I_{r+1}(B^{sat})=(f).                                         \tag{2.2}
\]

All theta Smith content disappears. If the unsaturated source is retained,

\[
 v_\pi(I_{r+1}(B))=v_\pi(f)+\sum_j a_j,                        \tag{2.3}
\]

but the second term is exactly the index paid for that source lattice; it
does not supply extra residual vanishing.

This gives the bordering--saturation dichotomy:

1. a noncompulsory frame preserves a complementary theta minor independent
   of the residual;
2. a compulsory frame forces the residual, but saturation cancels the theta
   determinant;
3. refusing saturation retains theta content only as an equal lattice-index
   cost.

The statement is invariant under unimodular row and column changes.

## 3. Several period coefficients

For

\[
 F=(F_1,\ldots,F_n),\qquad F_i=y_i e^{-x_i}-1,                  \tag{3.1}
\]

the first Koszul map has cokernel Fitting ideal

\[
 \operatorname{Fitt}_0(\operatorname{coker}F)=(F_1,\ldots,F_n).
                                                                    \tag{3.2}
\]

Tensoring its Koszul complex with a split theta comparison block changes it
only by a contractible factor. Tensoring with an unsaturated theta lattice
multiplies the determinant line by that lattice's index and pays the same
finite-place cost. Neither operation creates stronger residual vanishing.

The circuit contraction

\[
 q=c\cdot F                                                     \tag{3.3}
\]

is more selective. At the chosen point `F=0`, while `dF=omega` and
`c omega=0`, so `q` has order at least two. A one-by-one map given by
multiplication by `q` would preserve this. Its existence over a common
arithmetic ring, however, is exactly the framed exponential-period morphism
missing in Note 489; completing an invertible comparison matrix cannot
create it.

## 4. Consequence for theta interpolation

The determinant of Note 485 remains a useful rank reservoir: it proves that
the selected modular section is not identically zero. Direct block bordering
cannot make it amplify `F` or `c dot F` after saturation.

A viable bridge must therefore be genuinely nonsplit before taking
determinants. Its associated graded cannot be a theta isomorphism plus a
residual Koszul complex, and its integral extension class must survive source
and target saturation so that no complementary unit minor avoids the
residual. Target 5.1 of Note 489 is an integral extension problem, not a
request for a larger interpolation determinant.

## 5. Higher-Bockstein evidence

The exact computation `check-q5-higher-bockstein-smith.py` gives a concrete
warning. Every residue class at level five has the expected Smith staircase,
but at

\[
 (p,K,\text{sheets})=(41,48,02)                                \tag{5.1}
\]

the combined profile is

\[
 (0^{20},1^3,2),\qquad v_{41}(\det)=5=E_{41}+1.                \tag{5.2}
\]

The extra factor is a cross-class moment relation. Direct bordering either
retains it merely as unsaturated theta index or erases it after saturation.
The useful arithmetic target is instead to control

\[
 \sum_p\delta_p\log p,\qquad\delta_p=v_p(\det B_p),             \tag{5.3}
\]

while an independent nonsplit extension transfers the quadratic circuit
vanishing to the same determinant line.
