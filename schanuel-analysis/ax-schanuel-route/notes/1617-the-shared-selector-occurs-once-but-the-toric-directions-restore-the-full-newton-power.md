# Note 1617. The shared selector occurs once, but the toric directions restore the full Newton power

## 1. Verdict

Note 1612 bounded the shared Newton envelope by

\[
 \deg W_{Q,N}\le C_n\deg(V)Q^n(2N+2)^n.               \tag{1.1}
\]

Because all coordinate functions use the same selector $T$, it is natural
to ask whether sparse elimination replaces the factor $N^n$ by $N$.  The
answer is negative in the full toric-rank case.

Put $s=N-1$.  The Newton polygon of

\[
 L_N(T,Z)=\sum_{k=0}^{s}\binom{T}{k}(Z-1)^k           \tag{1.2}
\]

contains both a selector segment and a toric segment of lattice length $s$.
On an $n$-dimensional source consisting of the common selector plus
$n-1$ independent toric directions, a mixed-volume term chooses the
selector segment once and one toric segment from each remaining direction.
Its normalized determinant is

\[
                              s^n=(N-1)^n.              \tag{1.3}
\]

Thus common $T$ does occur only once, but it contributes one of the $n$
factors of $N$; the $n-1$ independent root directions contribute the other
factors.  Sparse BKK or toric Chow elimination therefore retains the same
$N^n$ worst-case exponent as (1.1).  It may improve constants and special
low-rank cases, but not the universal exponent needed to confront Note
1609's sampling lower bound.

## 2. Exact Newton polygon of the interpolant

For $s\ge1$, expansion in $T,Z$ shows that the Newton polygon
$P_s=\operatorname {Newt}(L_{s+1})$ contains

\[
 (0,0),\quad(s,0),\quad(1,0),\quad(1,s).               \tag{2.1}
\]

Indeed,

\[
 L_{s+1}(T,0)=(-1)^s\binom{T-1}{s},                    \tag{2.2}
\]

so the coefficients of $T^0,T^1,T^s$ at $Z^0$ are nonzero.  The coefficient
of $Z^s$ is $\binom{T}{s}$, whose coefficient of $T$ is also nonzero.
Consequently $P_s$ contains the two line segments

\[
 [0,se_T],\qquad e_T+[0,se_Z].                         \tag{2.3}
\]

The full support lies in the square $0\le\deg_T,\deg_Z\le s$, except that
the only point on the vertical axis is $(0,0)$.  Its convex hull is already
two-dimensional for $s\ge1$.  Therefore sparse support is genuinely
two-directional; selector-degree sharpness alone does not describe its
elimination cost.

Multiplication by $w_i$ and fixed Laurent monomials translates the Newton
polytope and does not affect mixed volume.

## 3. The defect-one quotient-lattice model

Consider the torus with coordinates

\[
 T,z_1,\ldots,z_n,qquad z_1\cdots z_n=1.              \tag{3.1}
\]

Its character lattice has rank $n$, with basis

\[
 e_T,e_1,\ldots,e_{n-1},qquad
 e_n=-e_1-\cdots-e_{n-1}.                              \tag{3.2}
\]

This is the local Newton lattice of a defect-one root cover whose toric
projection has the maximal possible dimension $n-1$.  For $1\le i\le n$,
let $P_i$ be the Newton polytope of $L_N(T,z_i)$ in this quotient lattice.
By (2.3), every $P_i$ contains

\[
 [0,se_T]quad\text{and a translate of}\quad[0,se_i]. \tag{3.3}
\]

Mixed volume is monotone under inclusion and invariant under independent
translations.  Select the $z_i$ segment from $P_i$ for
$1\le i<n$, and the $T$ segment from $P_n$.  The resulting segment mixed
volume is the absolute determinant

\[
 \left|\det(se_1,\ldots,se_{n-1},se_T)\right|=s^n.     \tag{3.4}
\]

With the normalized lattice convention, this proves

\[
 \boxed{\operatorname {MV}(P_1,\ldots,P_n)\ge(N-1)^n.} \tag{3.5}
\]

The argument uses only supports actually present in $L_N$, not a bounding
box.  For generic coefficients with these supports, Bernstein's theorem
realizes the mixed volume as the number of isolated torus solutions.  Hence
no theorem based only on these Newton supports can give a universal
$O(N^{n-1})$, let alone $O(N)$, elimination bound.

The same model can be embedded in the shared-root construction by taking a
toric defect-one locus with character relation $z_1\cdots z_n=1$ and choosing
generic remaining additive data.  It is a complexity witness, not a
minimal-counterexample example and not a claim that every $V$ attains
(3.5).

## 4. Matching sparse upper bound

Let $\tau$ be the dimension of the toric projection of the root cover
$X_Q(V)$.  Since $\dim X_Q(V)=n-1$, one has $0\le\tau\le n-1$.  On a toric
chart, the shared graph has one selector direction and at most $\tau$
independent root directions.  Sparse elimination therefore gives the safe
selector estimate

\[
 \deg W_{Q,N}
 \le C_{n,V}\,Q^n N^{\tau+1}                            \tag{4.1}
\]

after the fixed-degree non-toric directions and compactification charts are
absorbed into the constant.  Without a uniform bound on the toric equations
and their multidegrees, the completely uniform version retains
$C_n\deg(V)Q^nN^n$, as in Note 1612.

In the maximal case $\tau=n-1$, (4.1) is $O(Q^nN^n)$ and (3.5) proves that
the $N$ exponent is support-sharp.  If additional algebraic information
forces $\tau<n-1$, the exponent improves to $\tau+1$.  This is precisely a
toric-rank saving, not a saving caused merely by sharing $T$.

The Chow-height estimate has the same geometric factor.  Since coefficients
of $L_N$ have logarithmic height $O(N\log(2N))$, arithmetic sparse
elimination gives, safely,

\[
 h_{\rm Ch}(W_{Q,N})
 \le C_{n,V}Q^nN^{\tau+1}
 \bigl(H_V^++\deg(V)(N\log(2N)+\log(2Q))\bigr).         \tag{4.2}
\]

This records coefficient growth separately from mixed-volume growth.

## 5. Consequence for the polynomial sampling scale

For Note 1609,

\[
 N_R=\Theta(R^{n+1}),\qquad Q_R=O(R^{n+2}).             \tag{5.1}
\]

At maximal toric rank, the sparse bound remains

\[
 Q_R^nN_R^n
 =O\!\left(R^{n(n+2)+n(n+1)}\right)
 =O\!\left(R^{2n^2+3n}\right),                         \tag{5.2}
\]

which is the exponent already implicit in Note 1612's shared-envelope
construction.  It is worse than the separate-packet union exponent
$n^2+3n+1$ from Notes 1609 and 1613 for every $n\ge2$; for $n=1$ the two
exponents agree.  Sparse elimination does not reverse that comparison.

If toric rank is $\tau$, the exponent becomes

\[
 n(n+2)+(\tau+1)(n+1).                                  \tag{5.3}
\]

Even the extreme value $\tau=0$ gives $n^2+3n+1$, exactly the elementary
union exponent, not a power below the sampling lower bound $R$.  Therefore
toric sparsity alone cannot make the Newton envelope contradict Note 1605.

## 6. Exact remaining possibility

The shared construction can improve only if one proves more than a Newton
support estimate:

1. a defect-one theorem forcing low toric rank **and** cancelling the
   $Q^n$ Kummer-cover cost;
2. a non-generic coefficient identity that makes the graph projection have
   degree far below its mixed volume while retaining the selected standard
   roots;
3. an arithmetic height lower bound that exploits the exact binomial
   coefficients rather than their support.

The recurrence $L_N(j,Z)=Z^j$ supplies special coefficients, so option 2 is
not logically ruled out.  What (3.5) rules out is obtaining it from common
$T$, Newton sparsity, or generic toric elimination alone.

The checker `tools/check-shared-newton-mixed-volume.py` verifies the exact
support segments, the quotient-lattice determinant, the rank-dependent
exponents, and the comparison with the polynomial sampling ledger.

