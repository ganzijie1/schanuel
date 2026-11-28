# Large multiplier cutoffs and one-sided block Toeplitz finite sections

Date: 2026-11-28

## 0. Verdict

On a fixed rational curve, increasing the multiplier cutoff to

\[
E={N^u\over(\log N)^C}
\]

can cross the exact Bezout-degree threshold and therefore remove the
`exact-origin` codimension obstruction.  It does not by itself give a short
nonzero return.  The missing estimate is the height of a one-sided Bezout
inverse, equivalently the adjacent rank-one quotient covolume.

There is an explicit block Toeplitz family

\[
q_1(V)=1-HV,\qquad q_2(V)=V^d                         \tag{0.1}
\]

for which the adjacent index is one for every `E>=d-1`, while the quotient
covolume is `Theta(H^d)`, uniformly as `E` grows.  Repeating the source block
`L` times improves this only by `sqrt(L)`.  Moreover, the pair (0.1), up to a
common factor three, occurs as two consecutive corrected Roy jets of one
integer polynomial at `m=0`.

Thus large multipliers plus generic oversampling are insufficient.  A
positive proof must use an additional relation among the full Roy jet packet
that forces a low-height Bezout identity.  The example does not prove that
the full packet lacks such a relation.

```text
LARGE_E_CROSSES_BEZOUT_DEGREE_THRESHOLD:       YES
LARGE_E_ALONE_CONTROLS_BEZOUT_HEIGHT:          NO
ADJACENT_INDEX_EVENTUALLY_ONE_IN_MODEL:        YES
ADJACENT_COVOLUME_BOUNDED_INDEPENDENTLY_OF_H:  NO
GENERIC_DUPLICATION_GIVES_MORE_THAN_SQRT_L:    NO
HARD_PAIR_REALIZED_BY_TWO_JETS_OF_ONE_P:       YES
FULL_ROY_PACKET_HAS_A_SHORT_EXTRA_RELATION:    OPEN
SCHANUEL_PROVED:                               FALSE
```

## 1. Exact finite-section formulation

Let `q_1,...,q_s` be integer polynomials and let

\[
T_E:\bigoplus_{j=1}^s\mathbf Z[V]_{\le E}
       \longrightarrow \mathbf Z[V],\qquad
(A_j)_j\longmapsto\sum_j A_jq_j.                 \tag{1.1}
\]

In monomial bases this is a finite block Toeplitz convolution matrix.  Delete
its constant-coefficient row and call the resulting matrix `B_E`; call the
constant row `c_E`.  A vector in `ker B_E` returns nontrivially precisely when

\[
\sum_j A_jq_j=a\ne0.                              \tag{1.2}
\]

Suppose a Bezout identity

\[
\sum_j A_jq_j=a,qquad \max_j\deg A_j\le E_0       \tag{1.3}
\]

is known.  Then every `E>=E_0` has a returning vector.  Its adjacent index
divides `|a|`, and its primitive rank-one quotient covolume is at most the
Euclidean coefficient norm of `(A_j)_j`.  This is the precise positive effect
of increasing `E`: it crosses a degree/existence threshold.

Nothing in (1.3) bounds that coefficient norm.  Siegel lemma applied to the
large kernel controls many short directions, but a return is again a relative
last-minimum problem.

## 2. A sharp causal Bezout family

For (0.1), whenever `E>=d-1`, there is the identity

\[
\left(\sum_{i=0}^{d-1}H^iV^i\right)(1-HV)+H^dV^d=1. \tag{2.1}
\]

Hence the adjacent index is one.  The displayed returning vector gives

\[
\operatorname{covol}(K_E/K_{E,0})^2
\le H^{2d}+\sum_{i=0}^{d-1}H^{2i}.                \tag{2.2}
\]

Conversely, every identity

\[
A(V)(1-HV)+B(V)V^d=1                              \tag{2.3}
\]

with `deg A,deg B<=E` satisfies, on evaluating at `V=1/H`,

\[
B(1/H)=H^d.                                       \tag{2.4}
\]

Cauchy--Schwarz therefore gives

\[
\|(A,B)\|_2^2\ge\|B\|_2^2
\ge {H^{2d}\over\sum_{i=0}^{E}H^{-2i}}
>H^{2d-2}(H^2-1).                                 \tag{2.5}
\]

The same inequality holds after adding any polynomial syzygy, so it is a
lower bound for the orthogonal quotient norm itself, not merely for the
particular representative (2.1).  Combining (2.2) and (2.5),

\[
\operatorname{covol}(K_E/K_{E,0})=\Theta(H^d)      \tag{2.6}
\]

uniformly for all `E>=d-1`.  More multiplier columns slightly improve the
constant, then converge to a positive boundary-layer value of this order.

The obstruction is one-sided.  The symbol
`|1-Hz|^2+|z|^{2d}` has no unit-circle zero, but this does not control the
causal finite-section inverse: the zero `z=1/H` inside the disk forces the
large boundary coefficient in (2.4).  A two-sided Toeplitz spectral gap is
therefore not the needed theorem.

## 3. Oversampling gives only a square-root gain

Repeat every source block `L` times.  If the returning identity is written
with coefficients `(A_l,B_l)`, evaluation at `1/H` gives

\[
\sum_{l=1}^L B_l(1/H)=H^d.                        \tag{3.1}
\]

Two applications of Cauchy--Schwarz yield

\[
\sum_l(\|A_l\|_2^2+\|B_l\|_2^2)
\ge {H^{2d}\over L\sum_{i=0}^E H^{-2i}}.          \tag{3.2}
\]

For literal duplicated columns the Gram matrix calculation is exact: the
quotient covolume is divided by `sqrt(L)`.  Polynomially many duplicate jets
can save only `(1/2)log L` in logarithmic height and cannot cancel a
`d log H` barrier.

## 4. Realization by adjacent corrected Roy jets

Let `D=d/dZ+W d/dW` and define

\[
R(Z)=1-HZ-dZ^{d-1},\qquad
P(Z,W)=3Z^d+(W-3)R(Z).                             \tag{4.1}
\]

At `m=0`, so that `Z=V` and `W=3`, direct calculation gives

\[
P(V,3)=3V^d,\qquad (DP)(V,3)=3(1-HV).             \tag{4.2}
\]

Thus the hard Toeplitz pair is compatible with the corrected order of
derivation and specialization and is not an arbitrary matrix artifact.
However, higher derivatives of this `P`, and the blocks from other `m`, add
columns.  They may supply a cheaper identity.  Consequently (4.2) rules out
an argument based only on multiplier size and duplicated sampling; it is not
a counterexample to a theorem exploiting the complete orbit.

## 5. Active exponent budget

Write the current degree scales as

\[
A\asymp N^{t_0},\quad M\asymp N^{s_1},\quad
K\asymp N^{s_0},\quad t_0=1.2,\ s_1=0.7,\ s_0=1.25.
\]

For a fixed monic curve, reduction of a multiplier interval of length `E`
uses only `O(E+A)` target rows.  Taking

\[
E=N^u/(\log N)^C,qquad u>t_0,                    \tag{5.1}
\]

makes the curve-metric bookkeeping `O(E)=o(N^u)` and supplies approximately
`(M+1)K(E+1)` source columns.  This creates enormous nullity, but nullity is
not the return estimate.

The generic determinant/Siegel cost remains of order

\[
(E+A)\,h_q,                                       \tag{5.2}
\]

where the jet coefficient height `h_q` is at least of order
`N^{s_0}log N` in the active bookkeeping.  Its exponent is therefore at
least `u+s_0`, far above the desired `u`.  The explicit family is sharper:
with `d\asymp N^{1.2}` and `log H\asymp N`,

\[
\log\operatorname{covol}\asymp d\log H\asymp N^{2.2}, \tag{5.3}
\]

independently of how far `E` is increased past `d-1`.

## 6. What a successful full-packet theorem must add

The viable target is now narrower.  One must prove that the ideal generated
by all corrected Roy jets on the curve has a Bezout identity whose coefficient
height is `o(N^u)`, not merely that it is the unit ideal after enough shifts.
Equivalent useful formulations include:

1. a Roy-specific upper bound for the causal Bezout/Christoffel norm;
2. a lower bound for the projection of the constant row onto the saturated
   deleted-row kernel;
3. a structured subresultant estimate showing that an additional jet destroys
   every interior-disk near-common-zero obstruction such as (2.4);
4. a relative successive-minimum theorem for the complete confluent orbit,
   rather than for duplicated or generic columns.

Any claimed Toeplitz rescue should be tested against (0.1) and must identify
which full-orbit identity invalidates the evaluation obstruction.

## 7. Reproducible check

Run

```text
python computations/check_t4_h3_large_multiplier_toeplitz.py
```

The checker verifies exact index one, the rational lower and upper bounds,
monotonicity in `E`, exact `1/sqrt(L)` duplicate scaling, and the same-`P`
two-jet realization.
