# Theta--Kummer divisibility has not yet reached the factorial--Schur residual

## 1. An integral matrix whose determinant is Psi_D

Keep the notation of Notes 1430 and 1433.  Put

\[
 m_q=D-q+1,\qquad N=\sum_{q=0}^Dm_q={D+2\choose2},
 \qquad P_D(x)=\prod_{q=0}^D(x-q)^{m_q}.               \tag{1.1}
\]

Let `H_D` be the confluent evaluation matrix of the consecutive falling
factorials

\[
                         1,(x)_{\underline1},\ldots,
                         (x)_{\underline{N-1}}          \tag{1.2}
\]

at the nodes `q`, with derivative orders `0<=p<m_q`.  Let `M_D` use instead
the mixed-radix degrees

\[
                         k=i(D+1)+j,\qquad i+j\leq D.  \tag{1.3}
\]

For every `k`, reduce `(x)_underline{k}` modulo the monic polynomial `P_D`
and expand the remainder in the basis (1.2):

\[
 (x)_{\underline k}\bmod P_D
 =\sum_{r=0}^{N-1}c_{r,k}(x)_{\underline r}.           \tag{1.4}
\]

Polynomial division by a monic integral polynomial and the unitriangular
change between monomials and falling factorials show that every `c_(r,k)`
is an integer.  Let `C_D=(c_(r,k))` for the selected degrees (1.3).  Since
evaluation with all prescribed derivatives factors through
`Z[x]/(P_D)`, one has the exact integral factorization

\[
                         \boxed{M_D=H_D C_D.}           \tag{1.5}
\]

The consecutive confluent determinant is the universal factor `V_D`, while
Note 1430 gives `det M_D=+-V_D Psi_D`.  Therefore

\[
                         \boxed{|\det C_D|=\Psi_D.}     \tag{1.6}
\]

This is the correct integral object on which a proposed theta or Kummer
Smith gain must act.  Acting only on `M_D` can recover divisibility already
contained in `H_D` and hence in `V_D`; that gives no information about the
residual `Psi_D`.

Crucially, (1.5) is a composition of two maps in one rational vector space,
not a direct-sum decomposition and not a splitting of Smith modules.  Smith
invariants of a product do not in general decompose into the Smith invariants
of its factors.  Thus (1.6) permits subtraction of determinant valuations,
but no layer-by-layer subtraction of Smith factors is justified without a
saturated exact sequence or an explicit filtered chain map.

## 2. The natural recurrence on C_D is not the theta recurrence

Let `J_D` be multiplication by `x` on the integral quotient
`Z[x]/(P_D)`, written in the falling-factorial basis (1.2).  If `c_k` is
the full remainder column in (1.4), then

\[
                         c_{k+1}=(J_D-kI)c_k.           \tag{2.1}
\]

This is an integral but nonstationary matrix recurrence.  The selected
columns are a sparse subset of this orbit, with gaps determined by (1.3).
They do not form a Hankel moment matrix.

By contrast, Note 405 starts with a scalar DVR moment sequence `u_m` and a
Hankel matrix `(u_(i+j))`.  Its hypothesis is the stationary iterated
difference congruence

\[
                         (T^{t_p}-h_p)^r u_m\in p^rR.  \tag{2.2}
\]

The same difference acts on rows and columns because the entry depends on
`i+j`; this produces the doubled valuation.  Notes 410 and 425 obtain such
congruences from Hasse-invariant weight shifts and p-depleted or
Mazur-regularized Eisenstein moments.  Their periods are weight periods
derived from `p-1`.

None of these ingredients is presently identified with (2.1):

* `C_D` is a polynomial-remainder transition, not a modular moment Hankel
  matrix;
* its evolution uses the matrix `J_D-kI`, not a scalar stationary
  `T^t-h`;
* its row coordinate is remainder degree, not a second copy of the column
  weight index;
* its selected degrees depend on `D` and are not one consecutive weight
  window;
* the theta lattices carry Bernoulli, Hasse and primitive-source
  normalizations absent from `C_D`.

Thus the double-difference lemma cannot simply be applied to `C_D`.

## 3. What the elementary polynomial congruence already pays for

Falling factorials and their derivatives are integral polynomials.  Shifts
of an integer node by a multiple of `p^a` therefore admit ordinary Newton
difference divisibility.  On the confluent evaluation matrix `M_D`, this
is the same universal closeness of nodes that produces the factors

\[
                         (r-q)^{m_qm_r}                \tag{3.1}
\]

in `V_D`, together with the within-node derivative factorials.  At the
determinant-line level, (1.5) removes precisely this universal confluent
layer.  This statement does not assert a Smith-layer splitting; the warning
after (1.6) still applies.

Accordingly, a Kummer-style calculation on the raw rows of `M_D` is not
enough.  It must be shown to survive in the quotient transition `C_D`, or
its valuation must be explicitly reduced by `v_p(V_D)`.  The finite data
already prevent a blanket automatic claim: for `D=2`,

\[
 Q_2=K_2/V_2=2^5 3^4 5,\qquad \Psi_2=11,             \tag{3.2}
\]

so none of the denominator primes divides the residual.

## 4. Audit of the earlier theta carriers

The relevant earlier results remain valid in their own normalization:

1. Note 405 proves a conditional doubled valuation for a Hankel moment
   determinant from all iterated Kummer differences.
2. Note 410 proves Bernoulli-denominator content in balanced theta
   Wronskians.
3. Note 421 shows that the guaranteed Note 410 divisor is already present
   in the saturated source Pluecker lattice; it disappears from the
   primitive quotient.
4. Note 425 proves an all-branch restored Kummer filtration for modular
   q-expansions, but leaves integral target evaluation and primitive source
   saturation as an interface.
5. Note 427 shows that even in that modular Hankel problem primitive
   normalization is an additional p-adic-zeta valuation problem.

None of these notes defines maps from its modular source and target
lattices to the quotient lattice `Z[x]/(P_D)` which intertwine the theta
difference with (2.1).  None identifies its primitive determinant line with
`det C_D`.  Therefore there is currently **no proved chain map transferring
the theta Smith gain to `Psi_D`**.

This is a statement about the present construction, not a theorem that no
such chain map can exist.  The mismatch of recurrences rules out the naive
identification; a new arithmetic comparison could still be built.

## 5. The exact congruence/Smith interface required

Write

\[
 Q_D={K_D\over V_D},\qquad e_{p,D}=v_p(Q_D),\qquad
 C_D\sim_{\mathrm{SNF},p}
 \operatorname {diag}(p^{\alpha_{p,1}},\ldots,p^{\alpha_{p,N}}). \tag{5.1}
\]

Then

\[
                         v_p(\Psi_D)=\sum_i\alpha_{p,i}. \tag{5.2}
\]

The precise theorem needed for Note 1433 is:

### Residual Smith target

Find nonnegative errors `R_(p,D)` such that

\[
 \boxed{
 \sum_i\alpha_{p,i}\geq e_{p,D}-R_{p,D}\quad\text{for every }p,
 \qquad
 \sum_pR_{p,D}\log p=O(D^3\log D).}                 \tag{5.3}
\]

Equivalently,

\[
 \sum_p[e_{p,D}-v_p(\det C_D)]_+\log p=O(D^3\log D). \tag{5.4}
\]

This is exactly the desired reduced-denominator bound, now attached to a
specific integer matrix rather than an abstract determinant.

A theta proof of (5.3) would have to construct, prime by prime, a filtered
integral diagram whose lower horizontal map is `C_D` and whose upper map is
a theta/Kummer difference complex, with:

1. vertical maps landing in the actual remainder-degree and sparse-column
   lattices of `C_D`;
2. commutation with the relevant difference operators;
3. primitive/saturated vertical determinant cost included explicitly;
4. transferred Smith length at least `e_(p,D)-R_(p,D)` after that cost;
5. the aggregate error bound in (5.3).

If the vertical comparison has determinant valuation `h_(p,D)`, the usable
gain is the theta Smith length minus `h_(p,D)`, not the raw theta length.
This is the same source-saturation lesson as Notes 421 and 427.

An equivalent direct congruence theorem would exhibit row and column
operations on `C_D` itself which force Smith layers

\[
 \sum_{a\geq1}\#\{i:\alpha_{p,i}\geq a\}
                         \geq e_{p,D}-R_{p,D}.          \tag{5.5}
\]

Unlike a congruence for `M_D`, (5.5) cannot be satisfied merely by the
already-divided Vandermonde factors.

## 6. Verdict

Multilevel theta lifting remains a possible source of p-adic divisibility,
but it has not yet reached the concrete factorial-Schur residual.  The
correct bridge is not the slogan "both determinants have multiplicity."
It is an integral, source-saturated chain map to the remainder matrix `C_D`,
followed by the residual Smith bound (5.3).

Until that theorem is proved, the theta/Kummer gains of Notes 405, 410 and
425 cannot be entered as cancellation of `Q_D`.  The safe endpoint ledger
remains the one in Note 1433.

`tools/check-factorial-schur-remainder-matrix.py` verifies the integral
remainder construction, `M_D=H_D C_D`, `|det C_D|=Psi_D`, the recurrence
(2.1), and the `D=2` normalization obstruction through finite degrees.
