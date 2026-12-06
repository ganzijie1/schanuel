# RGL is the low-prefix rank formula

Keep the notation of Note 1192 and put

\[
 N_q=\sum_{i=1}^{h-1}4i=2h(h-1)=4q(2q+1).            \tag{1}
\]

Let `rho_head` be restriction of the common-image space `W_v` to
`E_1 union ... union E_(h-1)`, and let `rho_low` be restriction to every
complete row `(Q,d)` with `Q<Q_h`.  Since every head row is a low row,

\[
 \ker\rho_{low}\subseteq\ker\rho_{head},\qquad
 \operatorname{rank}\rho_{head}le
 \operatorname{rank}\rho_{low}.                       \tag{2}
\]

## Rank criterion

If the head stages are successively onto, then

\[
 \operatorname{rank}\rho_{head}=N_q.                  \tag{3}
\]

Under (3), the radial-gap lemma is equivalent to the single upper bound

\[
 \boxed{\operatorname{rank}\rho_{low}\le N_q.}        \tag{4}
\]

Indeed, (2)--(4) force equality of the two ranks.  Since the head target
is obtained from the low target by coordinate projection, equality of
ranks forces equality of kernels, which is exactly RGL.

Thus the stable-tail problem separates cleanly into:

1. the already required finite-head surjectivity;
2. a low-prefix rank **upper bound**, rather than another nonvanishing
   determinant.

## Audited formula

The actual common-image matrices give

| `(s,v)` | `q` | `N_q` | `rank rho_head` | `rank rho_low` |
|---:|---:|---:|---:|---:|
| `(2,1)` | 1 | 12 | 12 | 12 |
| `(3,2)` | 1 | 12 | 12 | 12 |
| `(4,3)` | 1 | 12 | 12 | 12 |
| `(3,1)` | 2 | 40 | 40 | 40 |
| `(4,2)` | 2 | 40 | 40 | 40 |
| `(4,1)` | 3 | 84 | 84 | 84 |

The first three relevant cases were also checked over `Q`; the displayed
larger table is over `F_1000003`.  In contrast, the low-prefix ranks of
the current Hermite image alone are respectively `42,48,54,142,152,328`.
The small rank (1) is therefore a property of the intersection equation,
not of causal support in one block.

## Popov interpretation

The current `v` chart at arm depth `q` has

\[
 (2q+2)+2q=4q+2=2h                              \tag{5}
\]

symbols.  Formula (1) is

\[
                 N_q=(h-1)(2h).                       \tag{6}
\]

The equality (6) suggests a normalized presentation with at most `h-1`
effective radial packets for each of `2h` generators.  Such a presentation
would be a sufficient proof of (4), but the equality of dimensions alone
does not imply equal Forney indices.  The raw source-cap filtration is in
fact nonrectangular; see Note 1194.  The canonical `2 x 2` arm flags of
Note 1139 give unit leading coefficients, while positive Hermite-excess
corrections must be controlled with their actual weights.

This identifies the exact all-order proof target for RGL:

> construct a weighted common-image Popov presentation whose total
> low-prefix degree is at most `2h(h-1)`, using the arm unit blocks to
> remove each excess cokernel without increasing that total degree.

Once this upper bound is established, head surjectivity supplies the
opposite inequality and Notes 1191--1192 propagate the first saturated
minor through the full tail.
