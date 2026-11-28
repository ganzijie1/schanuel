# Width-one boundary band: exact p-adic counterexample and repair audit

Date: 2026-11-28

## 0. Verdict

The proposed all-`s` width-one theorem is false.  Let

\[
 N=\lfloor s^2/2\rfloor,
 \qquad m_0=s,\qquad m_j=s-j+1\quad(1\le j<s).
\]

The assertion

\[
 \deg q<N,\quad q^{(r)}(j)\in\mathbf Z_p
 \ (0\le j<s,\ 0\le r<m_j)
 \quad\Longrightarrow\quad q(s)\in\mathbf Z_p                 \tag{0.1}
\]

fails for

\[
 (s,p,N)=(13,7,84).                                           \tag{0.2}
\]

Exact HNF gives endpoint grade

\[
 g_{13}=49.                                                    \tag{0.3}
\]

Thus the endpoint class has order `7^2` in the local quotient.  A completely
explicit dual polynomial is given below.  It has every prescribed derivative
integral, while its value at `13` has 7-adic valuation `-2`.

Adding the complete next antidiagonal `k+r=14` restores exact grade one, but
none of its individual columns does so.  Consequently the viable carrier is
not the fixed width-one band; it must be at least width two at `s=13`, or use a
prime-adaptive collection with at least two new channels.

```text
WIDTH_ONE_GRADE_ONE_FOR_ALL_s:                 FALSE
FIRST_NEW_FAILURE_AFTER_VERIFIED_RANGE:        s=13
EXACT_GRADE_s13:                               49
OBSTRUCTING_PRIME:                             7
LOCAL_EXTRAPOLATION_THEOREM_0_1:               FALSE
COMPLETE_NEXT_BAND_RESTORES_GRADE_ONE_s13:     TRUE
SINGLE_NEXT_BAND_COLUMN_SUFFICES_s13:          FALSE
SUBQUADRATIC_HEIGHT_FOR_WIDTH_ONE:              MOOT (EMPTY MONIC FIBER)
SCHANUEL_PROVED:                                FALSE
```

## 1. Exact duality with the derivative extrapolation statement

For the width-one carrier, the integral binomial change

\[
 z^r(e^z-1)^k
   =z^r\sum_{j=0}^k(-1)^{k-j}\binom{k}{j}e^{jz}               \tag{1.1}
\]

is unitriangular at every fixed `r`.  After separating the monic endpoint,
the lower exponential columns are exactly

\[
 z^r e^{jz},\qquad
 0\le r<m_j,quad 0\le j<s.                                  \tag{1.2}
\]

Let `A_s` be their first `N` derivative rows and let

\[
 b_s=(s^h)_{0\le h<N}                                        \tag{1.3}
\]

be the jet of `e^{sz}`.  For a row vector `lambda`, put

\[
 q_\lambda(X)=\sum_{h=0}^{N-1}\lambda_hX^h.                  \tag{1.4}
\]

Then the defining identity is

\[
 \langle\lambda,J_N(z^re^{jz})\rangle
   =\sum_{h<N}\lambda_h(h)_rj^{h-r}
   =q_\lambda^{(r)}(j),                                      \tag{1.5}
\]

and `lambda^T b_s=q_lambda(s)`.  Since a full-rank lattice over the DVR
`Z_p` equals its double dual,

\[
 b_s\in A_s\mathbf Z_p^Q
 \iff
 \bigl(A_s^T\lambda\in\mathbf Z_p^Q
       \Rightarrow \lambda^Tb_s\in\mathbf Z_p\bigr).         \tag{1.6}
\]

Equations (1.5)--(1.6) prove that (0.1) is not merely analogous to endpoint
grade one: it is exactly its local dual statement.

The global grade also has the determinantal-divisor formula

\[
 g_s={\Delta_N(A_s)\over\Delta_N([A_s\mid b_s])},             \tag{1.7}
\]

so

\[
 v_p(g_s)=min_Iv_p(\det A_{s,I})
          -\min_Jv_p(\det[A_s\mid b_s]_J).                    \tag{1.8}
\]

This is the exact `p`-ordering/valuated-Pluecker target.

## 2. Explicit 7-adic counterexample

Set

\[
 M=7^{10}=282475249,
 \qquad q(X)=M^{-1}\sum_{h=0}^{83}\ell_hX^h,                 \tag{2.1}
\]

where

```text
ell = [
0,0,0,0,0,0,0,80707214,121060821,242121642,242121642,
161414428,242121642,45963274,60652628,94586287,272918057,
141340110,212146553,252243813,144803591,134050294,269449505,
188955943,83387709,32872353,188638000,38566844,208693305,
46613749,114987361,246699992,185577707,266363167,101715184,
257064672,164302641,192247812,262080195,41089133,20671895,
254726948,185640889,240923781,121212945,192352587,221936974,
122148110,227055087,256078179,4730824,227291197,120730792,
87702503,205459247,278100354,78790683,109235282,39528392,
237977122,280903578,19377600,155136868,44852829,46500633,
211170658,195253577,111204167,123605365,156319470,29799012,
69831286,259185375,24670142,162117536,234495205,34314087,
2377980,2886318,234828,282447565,282474821,1,0]
```

Direct integer arithmetic verifies

\[
 \sum_{h=0}^{83}\ell_h(h)_rj^{h-r}\equiv0\pmod M
 \quad(0\le j<13,\ 0\le r<m_j),                              \tag{2.2}
\]

but

\[
 \sum_{h=0}^{83}\ell_h13^h
 \equiv46118408=8\cdot7^8\pmod {7^{10}}.                     \tag{2.3}
\]

Therefore all values in (2.2), divided by `M`, lie in `Z` (hence in
`Z_7`), whereas

\[
 q(13)\equiv {8\over49}\pmod{\mathbf Z_7},
 \qquad v_7(q(13))=-2.                                       \tag{2.4}
\]

This is a self-contained disproof of (0.1), independent of trusting an HNF
grade calculation.  The HNF calculation additionally proves that the exact
order is `49`, not merely a multiple of `49`.

An important subtlety is visible here: the endpoint is already in the image
modulo `7`.  The obstruction appears only at higher 7-adic depth.  A rank test
over `F_7` would miss it.

## 3. Why ordinary prefix p-ordering does not compute the grade

For prefix derivative multiplicities `mu_j`, the confluent Vandermonde minor
has

\[
 v_p(\det V_\mu)
 =\sum_j\sum_{r<\mu_j}v_p(r!)
  +\sum_{i<j}\mu_i\mu_jv_p(j-i).                              \tag{3.1}
\]

The second term is exactly a pair energy on the `p`-adic residue tree and can
be minimized by a small dynamic program.  This is the natural direct
application of Bhargava-style `p`-ordering.

It is not equal to the determinantal-divisor minimum (1.8).  Exact checks give

```text
triangle s=8:  true Smith grade = 5, prefix-energy prediction = 25
width-one s=9: true Smith grade = 1, prefix-energy prediction = 5
```

Non-prefix derivative selections contribute confluent Schur/Pluecker factors
whose cancellation lowers the Smith valuation.  Thus a proof based only on
minimizing (3.1) is invalid.  The required local object is the full valuated
matroid of all derivative columns, not just its prefix bases.

## 4. What Mahler, Amice, Bhargava, and Frobenius do and do not provide

Mahler's binomial basis gives the exact expansion

\[
 q(X)=\sum_n(\Delta^nq)(0)\binom Xn,                           \tag{4.1}
\]

and Amice identifies the corresponding orthonormal bases for continuous and
locally analytic `p`-adic functions.  Bhargava's order-`h` `p`-orderings treat
integer-valued divided differences and higher smoothness.  These results
justify Newton preconditioning and the local residue-tree energy (3.1), but
they do not imply the nonuniform finite jet extrapolation (0.1).  The explicit
counterexample shows that no such implication can be repaired by citing the
general theory.

Primary sources:

- K. Mahler, *An interpolation series for continuous functions of a p-adic
  variable*, J. reine angew. Math. 199 (1958), 23--34,
  https://content.ems.press/assets/public/full-texts/books/252/chapters/online-pdf/252-chapter-4989.pdf
- Y. Amice, *Interpolation p-adique*, Bull. Soc. Math. France 92 (1964),
  117--180, https://doi.org/10.24033/bsmf.1606
- M. Bhargava, *On P-orderings, rings of integer-valued polynomials, and
  ultrametric analysis*, JAMS 22 (2009), 963--993,
  https://doi.org/10.1090/S0894-0347-09-00638-9

The elementary Frobenius congruence

\[
 (1+T)^p-1-T^p\in p\mathbf Z[T]                               \tag{4.2}
\]

and Dwork-style strict coordinates remain useful for constructing
prime-adaptive added columns.  They cannot remove (2.4) while acting by a
`Z_7`-unimodular change inside the same truncated source lattice: the order of
the endpoint class is a lattice invariant.

## 5. Exact repair at s=13

Let the original monomial carrier contain `z^r y^k` with `k+r<=13`, and add
the complete next band

\[
 z^r y^k,\qquad k+r=14,quad 0\le k,r<13.                      \tag{5.1}
\]

Exact HNF gives

\[
 g_{13,\,k+r\le14}=1.                                        \tag{5.2}
\]

Testing every individual column in (5.1) against the exact quotient gives no
single-column repair.  Hence at least two next-band channels are necessary;
the full band is a certified sufficient repair.  Determining the minimum
subset and its shortest integral lift is the next finite-place/height task.

This changes the recommended carrier from fixed width one to either:

1. the width-two carrier `k+r<=s+1`; or
2. a prime-adaptive sparse carrier selected from the next band by the full
   valuated-Pluecker/Fitting state.

No Archimedean height theorem should be attempted for width one after `s=13`,
because its literal monic fiber is empty.

## 6. Reproduction

The low-memory prefix-energy audit is

```powershell
python computations/check_t4_h3_width_one_pordering_energy.py
```

It proves (3.1) by construction, reproduces the first mismatch with exact
Smith grades, and records the failure of the prefix-only heuristic.

The exact `s=13` HNF, explicit certificate, and single-column audit are

```powershell
python computations/check_t4_h3_width_one_exact_grade_next.py 13 0
```

The full next-band repair is checked by

```powershell
python computations/check_t4_h3_width_one_exact_grade_next.py 13 1
```

The exact runs use one HNF at a time (about 20--40 seconds in the present
environment) and do not retain large matrices after process exit.
