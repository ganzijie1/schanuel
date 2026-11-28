# Full-square middle-partial dual polynomial audit

Date: 2026-11-28

## 0. Verdict

The edge-saturated, middle-density `3/8` multiplicity polynomial remains a
quadratic dual obstruction after the unique degree correction is moved away
from the endpoint corner and into the middle band.  This fixes the corner
sample that invalidated the earlier attempted global lower bound.

For the full square carrier

\[
 \mathcal S_s=\langle z^r e^{jz}:0\le j,r<s\rangle,
 \qquad N=\lfloor s^2/2\rfloor,
\]

there is a polynomial `P_s` of degree `N-1` for which every nonzero sampled
jet lies in the fixed middle band.  Uniformly over those jets,

\[
 \log\frac{|P_s(s)|}{|P_s^{(r)}(j)|}
 \ge (0.1094-o(1))s^2.                              \tag{0.1}
\]

Consequently every rational relation

\[
 e^{sz}+\sum_{j,r<s}c_{j,r}z^re^{jz}=O(z^N)
\]

satisfies

\[
 \log\max(1,|c_{j,r}|)\ge(0.1094-o(1))s^2.          \tag{0.2}
\]

Thus even the full `s` by `s` square cannot meet the required
`log H=o(s^2)` gate.  The obstruction concerns this particular
half-quadratic contact formulation; it is not a disproof of Schanuel's
conjecture.

```text
MIDDLE_PARTIAL_DEGREE_N_MINUS_ONE:                  EXACT_VERIFIED
NONZERO_SAMPLES_ONLY_IN_MIDDLE_BAND:               EXACT_VERIFIED
FINITE_EXACT_MAXJET_S8_TO_S65:                      VERIFIED
FINITE_ENVELOPE_RATE_ABOVE_POINT_ONE:               NUMERIC_VERIFIED
ASYMPTOTIC_GROWING_DERIVATIVE_TRANSFER:             PROVED
FULL_SQUARE_HEIGHT_o_s2:                            IMPOSSIBLE
SCHANUEL_PROVED:                                    FALSE
```

## 1. The corrected multiplicities

Start with the same bounded-discrepancy discretization of

\[
 \alpha(x)=1\quad(0\le x\le1/10\text{ or }9/10\le x\le1),
 \qquad
 \alpha(x)=3/8\quad(1/10<x<9/10).                  \tag{1.1}
\]

At every selected lattice site put the full multiplicity `s`.  If `s` is
even, lower one selected middle site from `s` to `s-1`.  If `s` is odd, put
the additional multiplicity `(s-3)/2` at one unselected middle site.  In
both cases

\[
 \sum_j n_j=N-1.                                    \tag{1.2}
\]

Set

\[
 P_s(x)=\prod_{j=0}^{s-1}(x-j)^{n_j}.               \tag{1.3}
\]

All edge sites have `n_j=s`, so all sampled derivatives of order below `s`
vanish there.  The only surviving samples have
`(s-1)/10<j<9(s-1)/10`, including the partial site.  This is the precise
property lost when the degree correction was previously placed at `s-1`.

## 2. Leading-root potential

At a surviving site write

\[
 P_s(x)=(x-j)^{n_j}Q_j(x).
\]

The bounded-discrepancy Riemann sums for (1.1), including the logarithmic
singularities with an `O(s log s)` endpoint error, give uniformly over the
middle band

\[
 \log\frac{|P_s(s)|}{|Q_j(j)|}
 \ge (G-O(\log s/s))s^2,                            \tag{2.1}
\]

where the already certified continuous potential gap satisfies
`G>0.1094`.  Moving or changing one partial lattice mass changes (2.1) by
only `O(s log s)`.

## 3. Growing derivatives cost only subquadratic height

Put `u=r-n_j`.  Expanding `Q_j(j+t)` and taking absolute values gives

\[
 |[t^u]Q_j(j+t)|
 \le |Q_j(j)|\frac{S_j^u}{u!},\qquad
 S_j=\sum_{i\ne j}\frac{n_i}{|j-i|}
 \le2s(1+\log s).                                  \tag{3.1}
\]

Since `P_s^(r)(j)=r![t^u]Q_j(j+t)` and `r,u<s`, the logarithm of the extra
factor in (3.1) is `O(s log s)=o(s^2)`.  Combining this with (2.1) proves
(0.1), including the growing derivative order rather than only fixed jets.
The dual identity then yields

\[
 |P_s(s)|\le s^2\max_{j,r}|c_{j,r}|
                         \max_{j,r}|P_s^{(r)}(j)|,
\]

which proves (0.2).

For the original carrier `z^r y^k`, substitute `y=e^z-1`.  For each fixed
`r`, the binomial change from `(e^z-1)^k` to `e^{jz}` is integral
unitriangular.  Its coefficient sup norm and the inverse norm cost at most
`exp(O(s))`.  Hence (0.2) transfers back to the original integral/rational
coefficient height without changing its quadratic leading rate.

## 4. Finite calibration

The checker constructs all coefficients and all surviving jets with exact
integers for

```text
s = 8,9,12,13,16,17,24,25,32,33,48,49,64,65.
```

The raw finite exponent oscillates strongly because the residue-class
discretization is coarse; for example it is `0.002835250905` at `s=64` and
`0.017143105340` at `s=65`.  These values are not evidence against the
asymptotic statement: the explicit uniform derivative envelope crosses
`0.1` at `s=640` on the audited even subsequence and at `s=1281` on the
audited odd subsequence.  The checker records these larger values as a
floating-point calibration of the proved `O(s log s)` estimate, not as the
proof of the asymptotic theorem.

## 5. Reproduction

Run

```powershell
python computations/check_t4_h3_square_middle_partial_dual.py
```

The exact phase is deliberately capped at `s=65`; the larger checks use the
closed derivative envelope and keep memory bounded.
