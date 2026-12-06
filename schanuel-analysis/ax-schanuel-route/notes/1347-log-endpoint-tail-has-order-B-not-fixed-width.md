# The logarithmic endpoint tail has exact order (B), not fixed width

## 1. Exact endpoint formula

Let

\[
 f(U)=\sum_{a=0}^{B-1}f_aU^a,
 \qquad \log(1+U)=\sum_{h\ge1}{(-1)^{h+1}\over h}U^h,
\]

and write (g_n=[U^n](f(U)\log(1+U))).  Beyond the source cap,
(n\ge B), one has the exact Cauchy-tail formula

\[
 \boxed{g_n=\sum_{a=0}^{B-1}{(-1)^{n-a+1}f_a\over n-a}.}       \tag{1}
\]

Put

\[
 D_B(n)=n(n-1)\cdots(n-B+1),\qquad
 H_n=(-1)^{n+1}g_n.
\]

Then

\[
 N_f(n):=D_B(n)H_n
 =\sum_{a=0}^{B-1}(-1)^af_a{D_B(n)\over n-a}                 \tag{2}
\]

is a polynomial in (n) of degree at most (B-1).  Therefore its (B)-th
forward difference is zero.  Restoring the alternating sign in (g_n)
gives the scalar endpoint recurrence

\[
 \boxed{
 \sum_{j=0}^{B}{B\choose j}D_B(n+j)g_{n+j}=0,
 \qquad n\ge B.}                                           \tag{3}
\]

Thus logarithmic propagation is finite-state, but the natural state has
width (B), which in the amplitude problem is (B=2L+1).

Explicitly, set

\[
 S_n=(g_n,g_{n+1},\ldots,g_{n+B-1})^t.
\]

The transition (S_n\mapsto S_{n+1}) is the companion shift whose last
coordinate is

\[
 g_{n+B}=-{1\over D_B(n+B)}
 \sum_{j=0}^{B-1}{B\choose j}D_B(n+j)g_{n+j}.               \tag{3a}
\]

All denominators are nonzero for (n\ge B). This is an exact finite-state
machine, with time-dependent rational transition coefficients.

## 2. The order cannot be uniformly reduced

The map from the source coefficients to the first (k) exit coefficients is

\[
 (f_0,\ldots,f_{B-1})\longmapsto(g_B,\ldots,g_{B+k-1}),
\]

with matrix

\[
 C_{r,a}={(-1)^{B+r-a+1}\over B+r-a},\qquad
 0\le r<k,\quad 0\le a<B.                                \tag{4}
\]

After row and column signs are removed this is a Cauchy matrix.  Every
`k` by `k` northwest-compatible minor is nonzero, so

\[
 \boxed{\operatorname {rank}C=\min(k,B).}                  \tag{5}
\]

In particular the first (B) exits are independent functions of the (B)
source coefficients.  No endpoint automaton of width bounded independently
of (L) can encode arbitrary capped Newton polynomials.  The smallest
counterexamples to a proposed width (w) occur at (B=w+1): the first
(w+1) exit coefficients already have rank (w+1).

This is stronger and more precise than the unbounded geometric halo in the
central-row recurrence: even in one variable, before the Ferrers observation
is applied, the logarithmic endpoint state grows linearly with (L).

## 3. Why (L=5) nevertheless has only three births

For (L=5), (B=11), so the universal log-tail recurrence (3) has order
eleven.  The earlier-face Newton matrix modulo the audited primes has a
special three-dimensional kernel `(K_5)`.  Restricting (4) and then applying the
central Ferrers observation gives the border map

\[
 \beta_5:K_5\longrightarrow C_5.
\]

Note 1344 computes this restricted modular map and obtains

\[
 \operatorname {rank}(\beta_5)_{q\le11}=1,
 \qquad
 \operatorname {rank}(\beta_5)_{q\le12}=3.                 \tag{6}
\]

Equivalently, the restricted eleven-state system has one observable state on
the first shell and two additional observable states on the second shell.
The pivot labels are

\[
 (11,7),\qquad(12,5),(12,7).                               \tag{7}
\]

This explains the (1+2) birth split without mistaking the dense later tail
for new state.  But (6) is a property of the special subspace (K_5) and the
moving Ferrers observation, not a universal fixed-width recurrence for
(log(1+U)).

For arbitrary (L), the correct finite object is therefore the restriction
of the (B=2L+1) Cauchy endpoint system (1)--(4) to (K_L), followed by the
two central-wall observation maps.  A uniform proof must determine the
observable rank filtration of this restricted system.  It cannot replace the
system by an (L)-independent endpoint jet solely from the logarithm.

## 4. Verification

Run

```text
python tools/check-log-endpoint-tail-recurrence.py --max-B 15
```

The checker works over (mathbf Q).  It verifies (1), the recurrence (3),
rank formula (5), and the minimal width counterexamples for every tested
(B).  The separate actual-matrix analyzer
`tools/analyze-l5-newton-kernel-polynomials.py` supplies the restricted
(L=5) filtration (6)--(7).
