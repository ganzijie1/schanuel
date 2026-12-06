# Note 2176. Separable theta--Cauchy convolution cannot create extra content

## 1. The coupled matrix

Let (B\in M_{r,K}(\mathbf Z)) have row rank (r), and let

\[
 R_K=\operatorname {diag}_{1\le j\le K}(Q\ \ p),
 \qquad \gcd(p,Q)=1.
\]

Applying the same Cayley--Cauchy row convolution to the two coordinates in
every theta pair gives, up to a fixed interleaving of columns,

\[
 A=B R_K=[QB\mid pB]\in M_{r,2K}(\mathbf Z).             \tag{1.1}
\]

This contains every construction in which the additive Cayley index mixes
theta *levels* but does not distinguish the two Hasse coordinates inside a
level.

## 2. Exact determinantal divisor

For an (r)-subset (I\subset\{1,\ldots,K\}), a nonzero maximal minor of
(A) selecting one member of each duplicated column pair is

\[
 \pm Q^a p^{r-a}\det B_I.                               \tag{2.1}
\]

Every maximal minor has this form or is zero.  For fixed (I), the gcd of
the (2^r) choices is (|\det B_I|), because the set contains both
(Q^r\det B_I) and (p^r\det B_I) and (gcd(p,Q)=1).  Taking the gcd
over (I) proves

\[
 \boxed{\Delta_r([QB\mid pB])=\Delta_r(B).}             \tag{2.2}
\]

Thus a separable theta convolution inherits the Cayley--Cauchy content but
creates not one additional factor of (Q).

## 3. Exact saturated-kernel cost

The row Gram matrix is

\[
 AA^T=(Q^2+p^2)BB^T.                                    \tag{3.1}
\]

The saturated-kernel covolume formula and (2.2) therefore give

\[
 \boxed{
 \operatorname {covol}(\ker A)
 =(Q^2+p^2)^{r/2}
 {\sqrt{\det(BB^T)}\over\Delta_r(B)}.}                  \tag{3.2}
\]

Relative to (B), the theta lift costs exactly
((Q^2+p^2)^{r/2}\asymp Q^r).  Hence the (Q^{-r}) tangent gain of
Note 2173 is again consumed exactly, even when kernel completion is delayed
until after an arbitrary integral row convolution.

This is invariant under integral unimodular row and column changes.  It is
the exterior-algebra identity

\[
 \bigwedge^r[QB\mid pB]
 =\bigwedge^r B\ \otimes\ (Q,p)^{\otimes r},             \tag{3.3}
\]

with the primitive binary vector ((Q,p)) contributing content one and
Euclidean norm (sqrt{Q^2+p^2}) in each factor.

## 4. Consequence for the remaining route

The CTCD target stated at the end of Note 2174 is false for every separable
convolution (1.1).  A successful arithmetic coupling must remove the
independent (p)-versus-(Q) column choice before maximal minors are taken.
Concretely, it must contain at least one of:

1. a nonseparable column relation coupling different theta levels;
2. a Ferrers truncation for which the two Hasse supports have different
   Cayley transforms and no primitive complementary minor survives; or
3. a nonlinear exterior incidence whose equality case is forced into an
   exceptional locus.

The labelled conjugate-tuple rows of Note 2175 supply none of 1--2.  The
ordinary Cayley border supplies the same (B) on both Hasse alternatives.
Therefore the current explicit matrix is in the critical equality case,
and the only unexcluded branch among the three is the nonlinear
equality-to-exceptional-locus branch.  This conclusion is a theorem about
the matrix architecture, not a numerical failure at low order.

Run

    python tools/check-note2176-separable-theta-cauchy.py

