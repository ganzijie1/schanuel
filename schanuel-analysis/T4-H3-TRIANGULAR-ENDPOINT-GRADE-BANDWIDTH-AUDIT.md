# Triangular contact subspace: endpoint grade and missing bandwidth

Date: 2026-11-28

## 0. Verdict

Let

\[
 \mathcal T_s=\langle z^b(y-z)^a:a+b<s\rangle_{\mathbf Z},
 \qquad N=\lfloor s^2/2\rfloor,
\]

and let (A_s) be its first (N) derivative rows on
(y=e^z-1).  If (b_s) is the corresponding jet of (y^s), define the
endpoint grade

\[
 g_s=\min\{g>0:g b_s\in A_s\mathbf Z^{s(s+1)/2}\}.  \tag{0.1}
\]

Thus (g_s=1) is exactly the existence of an integral contact polynomial
inside this triangular support with literal coefficient one on (y^s).
Exact HNF computation gives

\[
\begin{array}{c|rrrrrrrrrrr}
s&2&3&4&5&6&7&8&9&10&11&12\\ \hline
g_s&1&1&1&1&1&2&5&125&7&7&343.
\end{array}                                                   \tag{0.2}
\]

Hence grade one first fails at (s=7).  The total-degree triangular
restriction is not a valid all-(s) replacement for the full rectangle.

The failure is nevertheless only one bandwidth layer away.  Put

\[
 \mathcal T_{s,w}=\langle z^ry^k:0\le r,k<s,
                         k+r\le s-1+w\rangle_{\mathbf Z}.       \tag{0.3}
\]

For every (7\le s\le12), exact HNF gives

\[
 g_{s,0}=g_s>1,\qquad g_{s,1}=1.                               \tag{0.4}
\]

Thus the minimum added total-degree bandwidth is exactly

\[
 w_{\min}(s)=1\quad(7\le s\le12).                              \tag{0.5}
\]

The first omitted antidiagonal (k+r=s), rather than the whole upper
rectangle, carries the missing integral saturation in this range.

```text
TRIANGULAR_ENDPOINT_GRADE_ONE_FOR_ALL_s:             FALSE
FIRST_FAILURE:                                       s=7, grade=2
MINIMUM_REPAIR_BANDWIDTH_s_7_TO_12:                  w=1
SINGLE_COLUMN_REPAIR_s_7_TO_11:                      YES
SINGLE_COLUMN_REPAIR_s_12:                           NO
SUBQUADRATIC_LITERAL_ANCHOR_HEIGHT_IN_TRIANGLE:       FAILS_AT_EXISTENCE
SCHANUEL_PROVED:                                      FALSE
```

## 1. Why this is a Smith-quotient computation

The changes

\[
 z^b(y-z)^a\longleftrightarrow z^by^a
 \longleftrightarrow z^re^{jz},\qquad r+j<s,
\]

are integral unitriangular on the total-degree triangle.  Therefore they
preserve the column lattice (L_s=A_s\mathbf Z^Q\), its Smith quotient

\[
 C_s=\mathbf Z^N/L_s,                                \tag{1.1}
\]

and the class of the fixed anchor jet.  Equation (0.1) says precisely

\[
 g_s=\operatorname{ord}_{C_s}([b_s]).                \tag{1.2}
\]

To compute it, take the row HNF (H_s) of (A_s^T).  Its first (N)
nonzero rows form a basis of (L_s^T).  If

\[
 u_s=H_s^{-T}b_s,
\]

then

\[
 g_s=\operatorname{lcm}_i\operatorname{den}(u_{s,i}). \tag{1.3}
\]

This determines the order of the endpoint class, not merely a modular
necessary condition.

## 2. A rigorous first counterexample

For (s=7), (N=24), use the exponential-triangular columns
(z^re^{jz}), (0\le j<7, 0\le r<7-j).  The centered vector

```text
ell = [
  0, 0, -16384, 0, -4096, 0, 2048, 10208,
  -1904, 15088, 16280, -14762, -8403, 11148,
  -13475, -4780, -11910, -7440, -2838, -1146,
  -279, -124, 1, 0
]
```

indexed by derivative orders (h=0,\ldots,23), satisfies

\[
 \ell^TA_7\equiv0\pmod {2^{15}},
 \qquad
 \ell^Tb_7\equiv2^{14}\pmod {2^{15}}.              \tag{2.1}
\]

This is an explicit finite certificate that (b_7\notin L_7).  HNF also
shows (2b_7\in L_7), hence the endpoint grade is exactly two.

Among the first omitted antidiagonal (k+r=7), the single channel

\[
 z^4y^3                                                     \tag{2.2}
\]

already restores grade one.  It is therefore the first concrete channel
missing from the triangular theta-two basis.

## 3. Minimum bandwidth and single-column repairs

The exact results inside the first omitted band are:

\[
\begin{array}{c|c|l}
s& w_{\min}&\text{single columns }(k,r)\text{ with }k+r=s
\\ \hline
7&1&(3,4)\\
8&1&(3,5)\\
9&1&(4,5)\\
10&1&(1,9),(2,8),(3,7),(4,6),(5,5),(6,4),(7,3),(8,2),(9,1)\\
11&1&(4,7)\\
12&1&\text{none}.
\end{array}                                                   \tag{3.1}
\]

For (s=12), all eleven first-band columns together restore grade one,
but no one of them does.  The completed computation therefore proves only

\[
 2\le m_{12}^{\min}\le11                                  \tag{3.2}
\]

for the minimum number of added columns.  No claim about whether a pair
suffices is made.

The coefficient multiplying a repairing column can be very large even
when one column suffices.  This is another reason to treat bandwidth and
height as separate invariants: grade-one recovery alone is not the
required (o(s^2)) Archimedean estimate.

## 4. What can and cannot be said about height

For (s\le6), where literal grade one still holds, an HNF lift followed
by LLL/Babai reduction gives the following *attainable* coefficient sup
heights (including the fixed anchor):

\[
\begin{array}{c|rrrrr}
s&2&3&4&5&6\\ \hline
H_{\rm attained}&1&2&153&8244&17816605.
\end{array}                                                   \tag{4.1}
\]

These are certified upper bounds, not shortest-vector claims.  For
(s\ge7), the literal-anchor feasible set inside (mathcal T_s) is empty,
so its shortest height is undefined (equivalently (+\infty)).  Canonical
HNF lifts for the scaled grade-(g_s) problem become enormous and do not
provide evidence for a subquadratic literal-anchor bound.

Thus the triangular theta-two reduction gives a clean rational block-LU
but loses exactly the integral affine property needed by the Schanuel
height gate.  A viable recurrence must retain at least selected channels
from the first omitted antidiagonal and perform saturation before norm
measurement.

## 5. Reproduction

Run

```powershell
python computations/check_t4_h3_triangular_endpoint_grade_bandwidth.py
```

The checker uses exact FLINT HNF arithmetic.  It verifies (0.2), (0.4),
the explicit (s=7) congruence certificate, all single-column statements
in (3.1), and the attainable heights in (4.1).  It does not enumerate
two-column subsets for (s=12).
