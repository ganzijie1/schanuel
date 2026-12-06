# The finite deficit-two probes form a causal principal-part band, not a sparse logarithm correction

## 1. Question audited

For each audited page `s` and level `m`, the finite checker of Note 1131
produces a vector `y_(s,m) in ker P` with

\[
 \widehat C_my_{s,m}=e_{(B+m,2)}.                           \tag{1}
\]

Every such vector belongs to the principal-part span of Note 1094.  The
present audit expands the selected canonical finite representative in the
actual source chart `(u,a,r,v)` and compares it with the normalized terminal
logarithm

\[
 b_m(B-1)^{-1}y_0.                                         \tag{2}
\]

For a chart label put

\[
 q_0=u+r+v,\qquad d_0=a+r+2v,qquad \sigma=d_0-q_0.         \tag{3}
\]

These are the lowest `t` degree, lowest deficit, and initial slope of its
symbol contribution.

The selected basis is the canonical modular nullspace basis used by
`check-d2-single-point-probe.py`.  It spans the explicit Note 1094
principal parts, but its individual columns have not been identified with
specific pairs `(i,k)` in `X_(i,k)`.  Thus the coefficients below are exact
finite coefficients of a principal-span representative, not yet a closed
formula for the canonical Laurent principal parts themselves.

## 2. Support table

The source-chart support of the isolated probe is:

| `s` | `m` | support | `u` range | `q_0` range | chart types used |
|---:|---:|---:|:---:|:---:|---:|
| 2 | 0 | 67 | 2--10 | 4--12 | 16 |
| 2 | 1 | 64 | 2--8 | 4--10 | 16 |
| 3 | 0 | 232 | 3--18 | 6--21 | 30 |
| 3 | 1 | 199 | 3--13 | 6--15 | 30 |
| 3 | 2 | 205 | 3--13 | 6--15 | 30 |
| 4 | 0 | 589 | 4--28 | 8--31 | 48 |
| 4 | 1 | 466 | 4--18 | 8--21 | 48 |
| 4 | 2 | 479 | 4--18 | 8--21 | 48 |
| 4 | 3 | 482 | 4--18 | 8--21 | 48 |

The support labels are identical modulo `1000003` and `1000033` in every
entry of the table.  Hence the zero pattern is not a one-prime accident.

Since the full chart has `R=2(s+1)^2` types, the probe uses exactly

\[
 R-2                                                        \tag{4}
\]

chart types for `s=2,3,4`.  This is already incompatible with a correction
involving only a fixed number of chart channels.

More strongly, the two omitted types are identical in every audited page
and level:

\[
 \boxed{
 \mathcal C_s^\sharp=
 \mathcal C_s\setminus\{(0,0,0),(1,0,0)\}.}                 \tag{4a}
\]

Thus the codimension-two block is concrete.  The retained deficit-two
target channels `(2,0,0)` and `(0,0,1)` both lie in
`\mathcal C_s^sharp`; the omitted `(1,0,0)` is the negative degree-one
partner in the raw `G_2` row, while `(0,0,0)` is the scalar chart unit.

## 3. The causal layer profile

The first source layers of the stable support have counts

\[
\begin{array}{c|l}
s=2&1,4,8,14,16,\ldots\\
s=3&1,4,9,15,24,28,30,\ldots\\
s=4&1,4,9,16,24,36,42,46,48,\ldots
\end{array}                                                  \tag{5}
\]

starting at `u=s`.  In particular the unsaturated prefix is

\[
 1,4,9,\ldots,s^2,                                         \tag{6}
\]

followed by a chart-truncated transition and then an `R-2` plateau.  This
is the Hilbert-layer signature of a causal inverse-symbol band.  It is not
the signature of a few translated logarithms.

The first two layer supports themselves have a closed stable form:

\[
 \operatorname {supp}Y_m[s]=\{(s,s,0)\},                    \tag{6a}
\]

\[
 \operatorname {supp}Y_m[s+1]=
 \{(s-1,s-1,1),(s,s,0),(s+1,s-1,0),(s+1,s,0)\}.            \tag{6b}
\]

At `u=s+2` there are nine entries while this square regime is available;
the displayed checker emits their labels.  Equations (6a)--(6b) strongly
suggest a two-parameter leading Ferrers square inside the saturated chart.
The coefficients, however, depend on the chosen finite probe and do not
yet show a small closed pattern.

For every audited `m>=1`, the selected representative is confined to

\[
 s\le u\le5s-2.                                             \tag{7}
\]

The striking feature of (7) is that its width is linear in `s`, whereas
the terminal source node is

\[
 B-1=s^2+3s.                                                \tag{8}
\]

Thus the finite solver does not correct the terminal logarithm locally.
It replaces it by a low-source principal-part packet.

## 4. Failure of the literal terminal-log correction ansatz

Normalize (2) to have value one at `(B+m,2)` and write formally

\[
 z_{s,m}=y_{s,m}-b_m(B-1)^{-1}y_0.                          \tag{9}
\]

For `m>=1`, the two summands in (9) have disjoint source regions in the
audited pages: `y_(s,m)` lies in the low band (7), while `y_0` lies at
`u=B-1`.  Consequently `z_(s,m)` contains the entire negative terminal
logarithm plus the entire low packet.  Its support is not smaller than that
of `y_(s,m)` and gives no sparse recursive correction.

This disproves the most optimistic ansatz

\[
 y_{s,m}=b_m(B-1)^{-1}y_0+
 \text{a bounded number of nearby source terms}.             \tag{10}
\]

It does not disprove a structured Toeplitz recursion across the full band.

## 5. The viable recursion suggested by the data

Let `Y_m(t)` denote the chart-vector polynomial represented by the low
packet.  Because `PY_m=0`, there is a power-series vector `W_m` with

\[
 G(t)Y_m(t)=t^BW_m(t).                                      \tag{11}
\]

Equation (1) prescribes a finite Ferrers prefix of `W_m`.  The layer counts
(5)--(7) suggest constructing `Y_m` causally in increasing `u`:

\[
 Y_m[u]=-\mathcal L_u^{-1}
 \sum_{j<u}G[u-j]Y_m[j],                                    \tag{12}

where `\mathcal L_u` is the active initial chart block at layer `u`.  The
squares in (6) say that the active block grows by the Hermite-chart Hilbert
filtration; (4a) and the plateau (4) say that, after saturation, (12) should
use the explicit fixed chart set `\mathcal C_s^sharp`.  The two excluded
directions provide the scalar/degree-one gauge against which the desired
deficit-two output is normalized.

This is the first finite pattern that has the right shape for an all-order
backflow eliminator.  What remains is to identify `\mathcal L_u`
symbolically and prove that its selected minors are units.  Merely
inverting the full finite wall matrix obscures this recursion and produces
the dense coefficients in the table.

## 6. Coefficient warning

The support is stable across the two primes, but the displayed signed
residues are generally not small prime-independent integers.  The checker
therefore combines two primes by CRT before rational reconstruction.  Even
with combined modulus about `10^12`, many coefficients are unrecovered and
the recovered leading coefficients typically have large, irregular
numerators and denominators.  Only a few terminal `m=0` coefficients reduce
to small values such as `1,1/2,-1/4`.  Therefore no factorial/binomial
coefficient formula is justified from these residues.  A symbolic solution
of (12), with a declared rational gauge, is needed before claiming a
characteristic-zero coefficient formula.

Likewise, support changes with `m` occur near the upper edge of the causal
band, but the selected RREF representatives are not nested in `m`.  Taking
their literal difference is basis-dependent and does not yet define the
recursion.

## 7. Verification

Run the compact two-prime profile with

```text
python tools/check-d2-principal-backflow-profile.py 2 3 4 \
  --primes 1000003 1000033 --summary
```

Use `--include-labels` to emit all source/chart support labels, and
`--include-coefficients` to emit the finite-field coefficients and signed
residues.  The checker also reports the `q_0,d_0,sigma` layer histograms.

The result is a finite structural audit.  It identifies the likely causal
codimension-two inverse-symbol recursion (12), but does not yet prove its
unit minors or turn it into an all-page isolated probe.
