# The window commutator is zero on the low-deficit relation strip

Status: the window-commutator problem of Note 1115 is reduced to the
already-isolated uniform old-row support inequality.  The reduction is
entrywise and valid in every page and characteristic zero.  More strongly,
each level commutator vanishes separately on the relevant strip; no
cancellation between consecutive levels is needed.  The actual residual
kernels through page four lie in this strip, so all four pairings
`K_m Gamma_m`, `K_m Gamma_(m+1)`, `K_(m+1) Gamma_m`, and
`K_(m+1) Gamma_(m+1)` vanish in the audit.

## 1. Exact crossing formula

Fix a wall row `(q,d)` with `q>=B` and put

\[
 c=q-B+1.
\]

The wall projection `P_q` retains precisely the source nodes `u>=c`.
Write

\[
 b_h(j)=[t^h]\left({e^t-1\over t}\right)^j,
 \qquad (Q_m)_{j+h,j}=b_h(j).
\]

For one chart kind `xi`, put `a_k=[t^kw^d]g_xi`.  Directly expanding

\[
 Gamma_m(q)=A_0^{full}(Q_mP_q-P_qQ_m)
\]

gives

\[
 \boxed{
 (Gamma_m(q,d))_{j,xi}=
 \begin{cases}
 -\displaystyle\sum_{h=c-j}^{m}b_h(j)a_{q-j-h},&j<c,\\[4pt]
 0,&j\ge c.
 \end{cases}}                                      \tag{1}
\]

An empty sum is zero.  Thus the commutator is exactly the collection of
Toeplitz paths which cross the moving window boundary.

## 2. The coefficient slope kills a whole strip

For a chart kind `xi=(a,r,v)`, every monomial contributing to
`a_k=coefficient(xi,d,k)` has

\[
 k=r+alpha+beta+ell,
 \qquad d=a+r+alpha+beta+2ell.
\]

Consequently

\[
 \boxed{d-k=a+ell\ge0.}                           \tag{2}
\]

In every summand of (1), `j<c` and `h<=m`, hence

\[
 q-j-h\ge q-(c-1)-m=B-m.                         \tag{3}
\]

Equations (2)--(3) prove the all-order rowwise vanishing theorem

\[
 \boxed{Gamma_m(q,d)=0\quad\text{whenever }d<B-m.} \tag{4}
\]

Right multiplication by `Q_m^{-1}` preserves a zero row, so (4) also
holds for the normalized commutator `Gamma_m Q_m^{-1}`.  The earlier
special case `q=B` is stronger in a different direction: there the
commutator is zero for every `d` because `b_h(0)=0` for `h>0`.

## 3. WCA is now only a support statement

Let `m=s-n`.  To kill both consecutive normalized commutators it suffices
that a relation `lambda` be supported on

\[
 d<B-(m+1).                                      \tag{5}
\]

Indeed (4), first with `m` and then with `m+1`, gives separately

\[
 lambda Gamma_mQ_m^{-1}=0,
 \qquad
 lambda Gamma_{m+1}Q_{m+1}^{-1}=0.              \tag{6}
\]

Therefore (6) implies `WCA(s,n)` without subtracting the two levels.

This identifies the exact remaining lemma:

> **Residual support bound `RSB(s,m)`.** Every vector of `K_m` is supported
> on boundary deficits `d<B-(m+1)`.

`RSB` is weaker than specifying the Ferrers pivots or proving JNB.  It is
the uniform old-row support inequality already left open in Note 1084.
Thus WCA is not a new independent determinant problem: it follows
immediately from that existing support problem.

There is considerable numerical room.  In every audited case through
`s=4`, if `n=s-m`, the complete coordinate support of `K_m` is

\[
 \boxed{2\le d\le n+\lceil n/2\rceil+1,}          \tag{7}
\]

whereas the commutator cutoff needed in (5) is

\[
 B-(m+1)=s^2+2s+n.                               \tag{8}
\]

In particular (7) is vastly stronger than needed.  Even the coarse bound
`d<=2s+1` would prove (5) for every `1<=n<=s`.

## 4. Consequence for the endpoint reduction

Assuming `RSB(s,m)`, the corrected normalized wall formula of Note 1115
reduces on `K_m` to

\[
 \lambda\widehat A_m^{win}
 =\lambda A_0^{win}+\lambda R_mP_qQ_m^{-1}.       \tag{9}
\]

For a shell class in `K_m/K_(m+1)`, subtracting (9) at two consecutive
levels yields the endpoint-only formula

\[
 \delta_{s,n}([\lambda])=\lambda(E_{m+1}-E_m).    \tag{10}
\]

So the remaining JNB problem is genuinely the finite endpoint-tail prefix
rank problem, once the old-row support bound is supplied.

## 5. Verification

Run

```text
python tools/check-tail-jnb-rank-profile.py 2:1 2:2 3:1 3:2 3:3 4:2 4:3 4:4 --primes 1000003
```

The checker now reports the complete deficit support of `K_m` and the
common cutoff (5), asserts the support inclusion, and checks all four
levelwise kernel/commutator pairings.  It also handles FLINT's `0 x 0`
representation of a zero-dimensional kernel without losing the ambient
boundary width.

The integer-arithmetic core of (2)--(5) is independently checked by Lean:

```text
cd lean_checks
lake env lean WindowCommutatorStripCheck.lean
```

That certificate treats coefficient vanishing below the slope as an explicit
hypothesis, then proves the crossing-degree bound and the common consecutive
strip with `omega`.  It does not assert the still-open residual support bound
`RSB(s,m)`.
