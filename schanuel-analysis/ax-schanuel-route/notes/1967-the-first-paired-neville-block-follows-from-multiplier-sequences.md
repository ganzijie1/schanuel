# Note 1967. The first paired Neville block follows from multiplier sequences

## 1. The remaining inequality

Note 1966 reduced positivity of the first paired Neville block to

\[
 (\theta Q(1))^2>Q(1)\theta^2Q(1),\qquad
 \theta=z{d\over dz},                              \tag{1.1}
\]

where

\[
 Q(z)=\left(1-{\theta\over B}\right)F(z),\qquad
 F(z)={}_3F_1\!\left(\begin{matrix}-n,-n,-x\\1\end{matrix};z\right), \tag{1.2}
\]

and

\[
 x=A-1=66N,\qquad B=2L=118N,qquad
 2\le n=m+1\le4N+1.                              \tag{1.3}
\]

This note proves (1.1) for the whole parameter range.  The mechanism is
real-rootedness, rather than a Pfaff--Saalschutz evaluation.

## 2. Legendre zeros and one multiplier sequence

Start with

\[
 P(z)=\sum_{k=0}^n(-1)^k{n\choose k}^2z^k.        \tag{2.1}
\]

The classical Legendre identity is

\[
 P(z)=(1+z)^nP_n\left({1-z\over1+z}\right).       \tag{2.2}
\]

The (n) zeros of the Legendre polynomial (P_n(t)) are simple and lie
in ((-1,1)).  The inverse Mobius map (z=(1-t)/(1+t)) sends them to
(n) simple positive zeros of (P).

Now use the sequence

\[
 \gamma_k=x^{\underline k}\quad(k\ge0).           \tag{2.3}
\]

Its exponential generating function is

\[
 \sum_{k\ge0}{\gamma_k\over k!}z^k=(1+z)^x.       \tag{2.4}
\]

Thus ((\gamma_k)) is a classical Polya--Schur multiplier sequence.
Applying its diagonal operator to (P) gives exactly

\[
 F(z)=\sum_{k=0}^n(-1)^k{n\choose k}^2
 x^{\underline k}z^k.                             \tag{2.5}
\]

Consequently (F) is real-rooted.  Since (x\ge n), all its
coefficients are nonzero and have signs ((-1)^k):

\[
 [z^k]F=(-1)^k{n\choose k}^2x^{\underline k}.     \tag{2.6}
\]

The polynomial (F(-z)) has strictly positive coefficients, hence no
positive zero.  As every zero of (F) is real and (F(0)=1), all
(n) zeros of (F) are positive.  Simplicity after applying the
multiplier is not needed below; roots may be counted with multiplicity.

## 3. The Euler correction preserves positive real-rootedness

Only a finite multiplier theorem is needed here.  On polynomials of
degree at most (n), the diagonal sequence

\[
 \delta_k=1-{k\over B}\qquad(0\le k\le n)         \tag{3.1}
\]

is an (n)-multiplier sequence whenever (B>n).  Its Schur--Szego
symbol is

\[
\begin{split}
 \sum_{k=0}^n{n\choose k}\delta_kz^k
 &=(1+z)^n-{nz\over B}(1+z)^{n-1}\\
 &=(1+z)^{n-1}\left(1+{B-n\over B}z\right).       \tag{3.2}
\end{split}
\]

All zeros in (3.2) are negative.  The finite Polya--Schur theorem
therefore says that coefficientwise multiplication by (delta_k)
preserves real-rootedness in degree at most (n).  But this diagonal
operator is exactly (1-\theta/B), so (Q) is real-rooted.

In the present range

\[
 B=118N>4N+1\ge n.                                \tag{3.3}
\]

Thus every (delta_k) is strictly positive.  Equation (2.6) shows
that (Q) still has strictly alternating, nonzero coefficients.
Exactly as for (F), all (n) zeros of (Q) are therefore positive.

## 4. The evaluation point is not a zero

Real-rootedness alone leaves the possibility (Q(1)=0).  Here a short
integrality argument excludes it.  Multiplying (2.6) by (B-k) gives

\[
 BQ(1)=\sum_{k=0}^n(-1)^k{n\choose k}^2
 x^{\underline k}(B-k).                           \tag{4.1}
\]

Every term with (k\ge1) is divisible by (x), while the (k=0)
term is (B).  Hence, for some integer (Z),

\[
 BQ(1)=B+xZ=118N+66NZ=2N(59+33Z).                 \tag{4.2}
\]

This cannot vanish because (33\nmid59).  Therefore

\[
 \boxed{Q(1)\ne0.}                                \tag{4.3}
\]

## 5. Root factorization proves the strict reverse Turan inequality

Write, with multiplicities,

\[
 Q(z)=C\prod_{i=1}^n(z-r_i),\qquad r_i>0.         \tag{5.1}
\]

At every positive (z) which is not a zero,

\[
 \theta^2\log Q(z)
 =-{\sum_{i=1}^n}{zr_i\over(z-r_i)^2}<0.          \tag{5.2}
\]

Since

\[
 \theta^2\log Q
 ={Q\theta^2Q-(\theta Q)^2\over Q^2},             \tag{5.3}
\]

evaluation at (z=1), justified by (4.3), gives

\[
\boxed{
 (\theta Q(1))^2-Q(1)\theta^2Q(1)
 =Q(1)^2\sum_{i=1}^n{r_i\over(1-r_i)^2}>0.}       \tag{5.4}
\]

This is precisely (1.1).  Combining (5.4) with Note 1966 proves

\[
 \boxed{\Phi_0>0\quad
 \text{for every }N\ge1\text{ and }1\le m\le4N.} \tag{5.5}
\]

By the Haynsworth equivalence in Note 1966, the first adjacent
even--odd tail pair always restores/preserves the alternating inertia,
even in the range where both scalar Neville pivots are negative.

## 6. Scope of the result

The first-pair gate is now closed without finite scanning.  The proof
uses only:

1. the Legendre zero theorem and the multiplier sequence
   (x^{\underline k});
2. the finite Schur--Szego multiplier criterion for (1-k/B);
3. the congruence obstruction (118N\notin66N\mathbb Z);
4. logarithmic concavity off the positive zero set.

The next unresolved step is not another first-pair estimate.  For
(r\ge1), the factor in Note 1966 contains the already-updated kernel
(R_K); one must either show that paired elimination induces another
positive-rooted multiplier polynomial, or find a matrix-valued
Schur--Szego/continued-fraction analogue.

Run

    python tools/check-note1967-first-pair-multiplier-sequences.py
