# Two relabeled arms plus finite wall corrections still do not lift the `+2` gap

Note 1158 shows that one lower arm acquires an extra factor `z^2` after the
natural relabeling.  This note checks whether the defect can be repaired by
combining both relabeled arms and adding finite polynomial corrections from
the two current spines.

## 1. Tested finite module

For an active block `(s,v)`, the target arm symbols are

\[
 \Phi_{a,r,v}=z^{a+r}(2+t)^r(1+t)^{-a}H_v(tz^2).
\]

The candidate lift module contains, for each arm, both natural lower
relabels `(a+2,r)` and `(a+1,r+1)` at level `v-1`, multiplied by `H_1(tz^2)`.
The wall correction module contains

\[
 t^j\Phi_{0,0,v},\quad t^j\Phi_{1,0,v}
 \qquad(0\le jle J).
\]

All coefficients are truncated to `t`-degree `<=K` and `z`-degree `<=D`; the
rank is computed exactly over `Q`.

## 2. First exact obstructions

The checker `tools/check-d2-arm-two-relabel-rank.py` gives:

\[
\begin{array}{c|c|c|c}
 (s,v)&(K,D,J)&\operatorname{rank}(\text{candidates})&
 \operatorname{rank}(\text{candidates}+\text{targets})\\ \hline
 (2,1)&(6,10,4)&14&16\\
 (3,1)&(6,10,4)&16&20\\
 (3,2)&(6,10,4)&14&16
\end{array}
\]

Thus neither target-arm pair lies in the span of both relabeled lifts and the
finite spine-wall corrections.  The obstruction is stable under enlarging
the truncation:

* `(s,v)=(2,1)` remains `10/12` at `(K,D,J)=(4,8,2)` and `18/20` at
  `(8,12,6)`;
* `(3,1)` remains `12/16` and `20/24`;
* `(3,2)` remains `10/12` and `18/20`.

The rank gap equals the number of target arms, so adding the second relabeled
arm does not create a hidden relation-compatible lift.

## 3. Interpretation

This is stronger than the one-arm `z^{-2}` support observation: even after
coupling both arm branches and allowing arbitrary tested finite spine-wall
polynomials, the target arm classes survive independently.  A successful
lift therefore needs a genuinely new wall generator, a cross-`v` syzygy, or
an explicit quotient that permits Hermite lowering.  Ordinary combinations
of the two natural relabelings cannot supply the missing `z^{-2}`.

The result is a finite exact rank obstruction, not an all-order impossibility
theorem; the checker records the tested truncation and correction family.
