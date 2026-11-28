# T4 actual collar: fixed Rees presentation, but no fixed once-paid Smith owner

## Verdict

The translated left collar admits one fixed based presentation, but its
actual Smith charge cannot be telescoped into an $O(1)$ fee. The exact
torsion-bearing relative complex at every step is

$$
\operatorname{Cone}(3I_4), \qquad H_0=(\mathbb Z/3)^4.
$$

Consequently the 3-primary determinant length rises by exactly four at every
cutoff. A based distinguished triangle or endpoint potential can rewrite
the sum as an endpoint difference, but that endpoint is

$$
(4q+6)\log 3,
$$

not a fixed one-time constant. Unimodular changes, mapping cones and
determinant-line functoriality cannot remove this torsion invariant.

There is nevertheless a useful positive result: the bulk has a fixed Rees
presentation and is $t$-torsion-free. Its tail is
$(\mathbb Z/3)[t]^4$, not a free primitive integral tail. Thus the exact
failure is SR3--SR5 of StableReesCokernelTail, rather than SR1--SR2.

## 1. Fixed symbol

With the bases of T4-FIXED-LEFT-COLLAR-ELIMINATION.md, put

$$
M(t)=A+tB:\mathbb Z[t]^6\longrightarrow\mathbb Z[t]^4.
$$

Two $4\times4$ minors are

$$
\det M_{0125}=2t, \qquad \det M_{0124}=2t-1.
$$

Their difference is one. Hence the maximal-minor ideal is the unit ideal,
$M(t)$ is a split surjection, and

$$
\operatorname{coker}M(t)=0.
$$

The actual conormal map is $3M(t)$. Since $M(t)$ is surjective,

$$
\operatorname{im}(3M)=3\mathbb Z[t]^4,\qquad
\operatorname{coker}(3M)=(\mathbb Z/3)[t]^4. \tag{1.1}
$$

Multiplication by $t$ on (1.1) is injective. Therefore this object does have
one fixed presentation and satisfies the literal $t$-colon condition

$$
(\operatorname{im}(3M):t^\infty)=\operatorname{im}(3M).
$$

The obstruction is integral 3-torsion, not Rees $t$-torsion.

## 2. Finite windows and the relative triangle

Let $\Phi_q$ be the truncation with sources $0\le s\le q$ and targets
$0\le t\le q+1$. Fixed integral elimination proves

$$
3\Phi_{q+1}\sim
[\,3I_4\oplus3\Phi_q\mid0_{*,2}\,]. \tag{2.1}
$$

After adding the inactive conormal roles, the same formula has 32 zero
columns. The zero columns contribute free degree-one homology but no
cokernel torsion. In the based derived category, (2.1) gives a split
relative triangle whose torsion-bearing summand is
$\operatorname{Cone}(3I_4)$; it also has the displayed free zero-source
summands. Its only torsion homology is $(\mathbb Z/3)^4$, so its 3-adic
Euler/determinant length is four.

The exact Smith forms are

$$
\operatorname{SNF}(\Phi_q)=1^{\,4q+5},2,\qquad
\operatorname{SNF}(3\Phi_q)=3^{\,4q+5},6. \tag{2.2}
$$

Thus

$$
\ell_3\operatorname{coker}(3\Phi_q)=4q+6,\qquad
\ell_3(q+1)-\ell_3(q)=4. \tag{2.3}
$$

Equation (2.3) is invariant under based unimodular equivalence and
distinguished triangles. It rules out a bounded actual Smith owner.

## 3. What endpoint telescoping does and does not do

Define the finite endpoint potential

$$
\Psi_q=(4q+6)\log3.
$$

Then every local collar contribution is indeed a coboundary,

$$
4\log3=\Psi_{q+1}-\Psi_q.
$$

This is a legitimate determinant cocycle, so it prevents accidental double
counting of intermediate windows. It does **not** make the cost $O(1)$:
the terminal endpoint still has $\Psi_q=\Theta(q)$. Calling this
"once-paid" is only bookkeeping unless the CommonRoy scale makes
$q=o(N^u)$, or a same-object Archimedean determinant supplies the exact
opposite endpoint term.

No such cancellation follows from the current integral collar data. To
claim it, one must return a based metrized determinant-line isomorphism for
the actual CommonRoy endpoint, with the finite $4q\log3$ and Gram term
computed in the same bases. A separately chosen metric or the raw divided
map is insufficient.

## 4. Stable Rees contract assessment

For the bulk actual symbol $3M(t)$:

| Field | Status | Exact reason |
|---|---|---|
| SR1 fixed presentation | PASS | one matrix $3(A+tB)$ |
| SR2 $t$-torsion-free cokernel | PASS | cokernel is $(\mathbb Z/3)[t]^4$ |
| SR3 monic integral Groebner--Schreyer | FAIL | image is $3\mathbb Z[t]^4$, with nonunit leading content 3 |
| SR4 free standard-monomial tail | FAIL | each layer is $(\mathbb Z/3)^4$, not a free $\mathbb Z$-layer |
| SR5 integral primitive splitting | FAIL | $\operatorname{coker}(3M)$ has 3-torsion |
| SR6 coefficient height | PASS locally | $A,B$ are fixed; this does not repair SR3--SR5 |

The raw divided symbol $M(t)$ passes the primitive bulk test because it is
split surjective, but replacing $3M$ by $M$ changes the actual integral
lattice by rank-growing index $3^{4q+6}$. That replacement is precisely the
charge under audit and cannot be used to erase it.

There is also a boundary distinction: the bulk cokernel of $M(t)$ is zero,
whereas finite windows have a moving two-dimensional top quotient and one
factor 2. Those are truncation-at-infinity data, not the cokernel of the
fixed bulk symbol. Therefore SR1--SR2 for (1.1) do not by themselves provide
the stable top coordinate or its Roy evaluation map.

## 5. Minimal missing interface

There are only two honest ways forward.

1. Prove the linear endpoint term is subcritical in the final Roy
   normalization, with the actual cutoff $q(N)$ and exponent $u$
   explicitly bound.
2. Return MetrizedActualCollarCancellation: one based determinant line for
   the actual finite and Archimedean lattices in which the Gram endpoint
   equals $-4q\log3+O(1)$, while preserving the primitive constant,
   evaluation, relation quotient and T2 metric.

Without one of these, the collar has a fixed local description but no fixed
once-paid global owner.

## Reproducible audit

Run:

    python computations/t4_actual_collar_once_paid_owner.py

Expected marker:

    T4_ACTUAL_COLLAR_ONCE_PAID_OWNER=PASS
