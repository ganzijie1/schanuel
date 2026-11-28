# The full square monic-contact carrier has unavoidable quadratic height

Date: 2026-11-28

## 0. Verdict

Let

\[
 N=\lfloor s^2/2\rfloor
\]

and suppose

\[
 e^{sz}+\sum_{0\le j,r<s}c_{j,r}z^re^{jz}=O(z^N).   \tag{0.1}
\]

Then every such rational or real normalized relation satisfies

\[
 \log\max(1,|c_{j,r}|)
 \ge 0.1s^2-O(s\log s).                              \tag{0.2}
\]

The integral Pascal transform changes logarithmic height by only (O(s)),
so the identical lower bound holds for every monic formal-group contact
polynomial

\[
 F(z,y)=y^s+\sum_{k<s}B_k(z)y^k,qquad \deg B_k<s,
 \qquad F(z,e^z-1)=O(z^N).                           \tag{0.3}
\]

Consequently the previously targeted

\[
 \log H(F)=o(s^2)                                    \tag{0.4}
\]

is impossible in the **entire full square**, not merely in compressed
bands.  This does not disprove Schanuel's conjecture.  It disproves this
particular fixed-square Hermite--Pade auxiliary-function architecture.

```text
FULL_SQUARE_ANCHORED_HEIGHT_LOWER_BOUND:       0.1s^2-O(s log s)
FULL_SQUARE_MONIC_HEIGHT_o_s2:                 IMPOSSIBLE
SUBLINEAR_BAND_SEARCH:                         SUPERSEDED
SCHANUEL_CONJECTURE:                           NOT_DECIDED
SCHANUEL_PROVED:                               FALSE
```

## 1. Exact dual identity

For every polynomial (P(x)=\sum_{h<N}\lambda_hx^h), pairing its
coefficient vector with the first (N) Taylor equations in (0.1) gives

\[
 P(s)+\sum_{j,r}c_{j,r}P^{(r)}(j)=0.                 \tag{1.1}
\]

Thus it is enough to construct one degree-(<N) polynomial whose endpoint
value exponentially dominates all sampled derivatives.

## 2. The already certified potential gap

Use the density

\[
 \alpha(x)=
 \begin{cases}
 1,&x\in[0,1/10]\cup[9/10,1],\\
 3/8,&x\in(1/10,9/10).
 \end{cases}                                         \tag{2.1}
\]

It has mass (1/2).  The exact Sturm and rational-log calculation in
`T4-H3-CORNER-EXPLICIT-MULTIPLICITY-UPPER-BOUND.md` proves

\[
 U(1)-\max_{1/10\le x\le9/10}U(x)>1094/10000>0.1,
 \qquad U(x)=\int_0^1\alpha(t)\log|x-t|dt.           \tag{2.2}
\]

There are grid subsets (E_s\subset\{0,\ldots,s-1\}) with uniformly
bounded counting discrepancy from (2.1), containing every boundary site.
Abel summation gives the discrete version of (2.2) with error
(O(s\log s)) after multiplicities of order (s) are inserted.

## 3. Put the parity defect in the free middle band

The crucial correction is to place the unavoidable degree defect at a
middle site, not at the endpoint corner.

For even (s=2n), choose (n) sites according to (E_s), put root
multiplicity (s) at all of them except one middle site, and put
multiplicity (s-1) there.  The total degree is

\[
 ns-1=N-1.                                           \tag{3.1}
\]

For odd (s=2n+1), put multiplicity (s) at (n) selected sites and
multiplicity (n-1) at one additional middle site.  Then

\[
 ns+(n-1)=N-1.                                       \tag{3.2}
\]

Let

\[
 P_s(x)=\prod_{j=0}^{s-1}(x-j)^{m_j}.                \tag{3.3}
\]

Every boundary node is fully saturated: (m_j=s).  Hence all its sampled
derivatives of orders (0,\ldots,s-1) vanish.  Every nonzero sample is in
the middle band where (2.2) applies.  This is the point missed when the
degree defect was previously placed at (j=s-1): that placement leaves one
corner derivative whose ratio to (P_s(s)) is only subquadratic.

## 4. Uniform derivative domination

At a surviving node write

\[
 P_s(x)=(x-j)^{m_j}Q_j(x).
\]

For (r=m_j+u<s), product expansion gives

\[
 |P_s^{(r)}(j)|
 \le |Q_j(j)|\exp(O(s\log s)).                       \tag{4.1}
\]

The bounded-discrepancy discretization of (2.2), including removal of the
self-interaction at the one partial middle site, gives uniformly

\[
 \log\frac{|P_s(s)|}{|Q_j(j)|}
 \ge 0.1s^2-O(s\log s).                              \tag{4.2}
\]

Therefore

\[
 \max_{j,r}\frac{|P_s^{(r)}(j)|}{|P_s(s)|}
 \le\exp(-0.1s^2+O(s\log s)).                        \tag{4.3}
\]

Insert (4.3) into (1.1).  Since there are only (s^2) sampled derivatives,
the triangle inequality proves (0.2).

## 5. Consequence for the Schanuel program

No amount of Smith saturation, PM recursion, LLL improvement, wider
total-degree bands, or prime-adaptive coordinate change can make (0.4)
true while the ambient support remains the same (s\times s) square and
the contact order remains (N\sim s^2/2).  The obstruction is already over
(\mathbf R).

The next auxiliary architecture must change at least one macroscopic
parameter:

1. use a non-square degree profile with a different limiting capacity;
2. change the contact/variable-degree ratio;
3. use several coupled marked anchors so the scalar dual identity (1.1)
   is replaced by a signed matrix pairing;
4. use a nonlinear determinant or exterior-power auxiliary object rather
   than one scalar Hermite--Pade relation.

Any replacement must be checked first against its continuum dual capacity;
otherwise lattice work can only optimize inside an impossible metric cone.

## 6. Reproduction

Run

```powershell
python computations/check_t4_h3_full_square_monic_height_obstruction.py
```

The checker verifies the parity-dependent degree (N-1), full saturation
of every boundary node, localization of all surviving samples to the middle
band, and finite discrete endpoint gaps.  The strict constant (0.1) comes
from the earlier exact Sturm/rational-log proof, not from floating-point
fitting.
