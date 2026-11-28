# T4-H3 arbitrary-derivative Schur-sector audit

Date: 2026-11-28

Status ledger:

```text
SUNKO_ARBITRARY_DERIVATIVE_DECODING:       APPLICABLE_WITH_COLLISION_CAVEAT
SUNKO_BLACKBOX_PROVES_S2_BOUND:            FALSE
RIBBON_STRUCTURE_FOR_ALL_SUBSETS:          FALSE
EXACT_MULTIPLICITY_SECTOR_DECOMPOSITION:    PROVED
INITIAL_SECTOR_EQUALS_FULL_PARTITION:      FALSE
UNIFORM_SUBEXPONENTIAL_SCHUR_FACTOR_BOUND: OPEN
S2_FREE_ENERGY_EQUIVALENCE:                OPEN
CANDIDATE_LIMIT_PROMOTED_TO_THEOREM:       FALSE
SCHANUEL_PROVED:                           FALSE
```

## 1. Question and normalization

Put (M=\lfloor s^2/2\rfloor), and let

\[
 A_{h,(j,r)}=(h)_rj^{h-r},\qquad
 0\leq h<M,\quad 0\leq j,r<s.
\]

For a column selection (R=(R_0,\ldots,R_{s-1})), write

\[
 m_j=|R_j|,\qquad |m|=M,
 \qquad D_R=\det A[:,R].
\]

The initial selection of the same multiplicity is

\[
 R_j^0=\{0,1,\ldots,m_j-1\}.
\]

Its determinant is explicit:

\[
 D_m^0=
 \left(\prod_j\prod_{a=0}^{m_j-1}a!\right)
 \prod_{i<j}(j-i)^{m_im_j}.
\]

For the external determinant, append (b_h=s^h).  If 
\(|m|=M-1\), then

\[
 D_{m,\mathrm{ext}}^0=D_m^0\prod_j(s-j)^{m_j}.
\]

These are the initial-segment sectors already isolated in the growing-
confluence partition-ratio audit.

## 2. What Sunko actually supplies

[Sunko, *Evaluation and spanning sets of confluent Vandermonde forms*,
arXiv:2209.02523](https://arxiv.org/abs/2209.02523) gives an exact decoding of
arbitrary derivatives of a Vandermonde by a signed Laplace block expansion.
After equal derivative labels are grouped, its block determinants are Schur
numerators.  This is the right combinatorial language for arbitrary jet
choices.

Two restrictions are decisive here.

1. Sunko starts with distinct variables.  The present matrix has clusters of
   variables already collided at the nodes (0,1,\ldots,s-1).  One must take
   the appropriate leading collision coefficients; direct substitution can
   turn nonzero decoded terms into zero.
2. The ribbon correspondence in that paper is for **regular forms**, whose
   sorted derivative labels have successive differences only (0) or (1).
   A general subset (R_j\subset\{0,\ldots,s-1\}) need not be regular.

Consequently the full minor is in general a signed sum of specialized Schur
blocks, not one positive Schur or ribbon factor.  Schur positivity cannot be
applied termwise after the signed Laplace sum and collision extraction.

## 3. Exact sector decomposition

Define the generalized factor at the fixed integer nodes by

\[
 \Phi_R=\frac{D_R}{D_m^0}.
\]

For each admissible multiplicity vector set

\[
 Q_m=\sum_{R:\,|R_j|=m_j}\Phi_R^2.
\]

Then Cauchy--Binet, merely regrouped by (m), gives the exact identity

\[
 Z_s=\sum_{|m|=M}(D_m^0)^2Q_m,
 \qquad
 Z_s^{(0)}=\sum_{|m|=M}(D_m^0)^2.
\tag{3.1}
\]

There is an identical external identity with

\[
 \Phi_{R,\mathrm{ext}}
 =D_{R,\mathrm{ext}}/D_{m,\mathrm{ext}}^0,
 \qquad Q_{m,\mathrm{ext}}=\sum_R\Phi_{R,\mathrm{ext}}^2.
\tag{3.2}
\]

Thus (Z_s/Z_s^{(0)}) is a positive weighted average of the (Q_m)'s.
In particular,

\[
 1\leq \frac{Z_s}{Z_s^{(0)}}\leq \max_m Q_m,
 \qquad
 1\leq \frac{Z_{s,\mathrm{ext}}}{Z_{s,\mathrm{ext}}^{(0)}}
 \leq \max_m Q_{m,\mathrm{ext}}.
\tag{3.3}
\]

Writing (K_s=Z_{s,\mathrm{ext}}/Z_s) and

\[
 K_s^{(0)}=Z_{s,\mathrm{ext}}^{(0)}/Z_s^{(0)},
\]

one obtains the rigorous two-sided comparison

\[
 -\log\max_mQ_m
 \leq \log\frac{K_s}{K_s^{(0)}}
 \leq \log\max_mQ_{m,\mathrm{ext}}.
\tag{3.4}
\]

This reduces equality of the two (s^2)-scale boundary free energies to a
concrete missing estimate: both maxima in (3.4) must be
\(\exp(o(s^2))\), or else one must prove a sharper weighted cancellation
between the base and external ensembles.  No such estimate follows from the
decoding theorem alone.

## 4. Homogeneity and why the factor is not a Schur polynomial

Let the chosen orders at node (j) be

\[
 0\leq r_{j,0}<\cdots<r_{j,m_j-1}<s
\]

and define the gap excess

\[
 e(R)=\sum_j\sum_{a=0}^{m_j-1}(r_{j,a}-a)\geq0.
\]

Under a simultaneous node dilation (x_j\mapsto tx_j), exact homogeneity
gives

\[
 D_R(tx)=t^{M(M-1)/2-\sum r_{j,a}}D_R(x),
 \qquad
 \Phi_R(tx)=t^{-e(R)}\Phi_R(x).
\tag{4.1}
\]

For arbitrary orders, therefore, 
\(D_R/D_m^0\) has negative degree whenever (e(R)>0).  It is a rational
collision quotient, not an ordinary Schur polynomial.  The possible excess
is (O(s^3)).  A bound which ignores (4.1), the collision denominators, or the
signed block sum can lose far more than the desired (s^2) boundary scale.

## 5. Exact small cases

The checker enumerates every minor over the integers for (s=2,3).  It finds:

| (s) | sector | initial/full partition mass | max ( |\Phi| ) |
|---:|:---|:---|---:|
| 2 | base | (3/5) | 1 |
| 2 | external | (5/7) | 1 |
| 3 | base | (822/24552\approx0.03348) | 12 |
| 3 | external | (5248/48168\approx0.10896) | 6 |

Already at (s=3), the factors include both negative and nonintegral values.
This simultaneously disproves:

- exact dominance of the initial sector;
- a factor bound ( |\Phi_R|\leq1);
- identification of every factor with a positive integral Schur evaluation.

The signs do not cancel in (Z_s), because Cauchy--Binet squares each full
minor.  Cancellation inside the Sunko block expansion can still be essential
for the size of an individual minor.

## 6. The entropy obstruction at exactly the target scale

At fixed cardinality (M\sim s^2/2), the number of arbitrary derivative
subsets is

\[
 \binom{s^2}{M}
 =\exp\bigl((\log2)s^2+O(\log s)\bigr).
\tag{6.1}
\]

Hence even a hypothetical uniform estimate

\[
 |\Phi_R|\leq \exp(o(s^2))
\]

would not by itself prove (Q_m=\exp(o(s^2))): naive counting still costs
\((\log2)s^2).  One needs at least one of the following genuinely stronger
inputs:

1. an energy penalty depending on the gap excess (e(R)) that beats the
   subset entropy;
2. a determinantal or tableau generating identity summing the squared
   collision factors without enumeration;
3. a joint large-deviation principle for ((m,R)), followed by proof that the
   base and external optimizers have the same derivative-pattern bulk free
   energy.

Sunko's finite decoding is algebraically exact, but it supplies none of these
uniform asymptotic estimates.  The candidate value
\(\frac34\log3-\log2\) therefore remains a candidate and is not promoted to
a theorem by the Schur/ribbon reformulation.

This is the precise no-black-box conclusion: the paper supplies an exact
finite expansion, not a uniform estimate for its collision-specialized,
signed Schur sums.  Any proof of (s^2)-scale equivalence must add a new
energy-versus-entropy theorem for those sums (or bypass them by an operator
identity).  Quoting Schur positivity or the ribbon classification alone does
not establish the required bound.

## 7. Reproducibility

Run:

```powershell
python computations/check_t4_h3_arbitrary_derivative_schur_sector.py
```

The checker uses exact integer/rational arithmetic, enumerates only (s\leq3),
and has low memory use.
