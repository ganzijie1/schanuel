# The low-prefix Popov profile is weighted, not rectangular

Note 1193 proves that RGL follows from the total low-prefix rank bound

\[
 \operatorname{rank}\rho_{low}\le4q(2q+1).             \tag{1}
\]

A tempting proof would assign exactly `h-1=2q` radial degrees to each of
the `2h=4q+2` current chart symbols.  The actual current-source filtration
shows that this coordinatewise rectangular statement is false.

## 1. Intrinsic cap profile

For a current source cap `U`, let `W_(<=U)` be the common images admitting
a representative whose current-level source coordinates have radial index
at most `U`.  Record the positive increments

\[
 f_q(U)=\dim\rho_{low}(W_{\le U})-
        \dim\rho_{low}(W_{\le U-1}).                  \tag{2}
\]

Modulo `1000003`, the nonzero increments are

\[
\begin{array}{c|c|c}
q& (f_q(U))_{f_q(U)>0}&\text{sum}\\ \hline
1&(6,4,2)&12\\
2&(8,10,8,6,4,4)&40\\
3&(8,14,14,12,10,8,6,6,6)&84\\
4&(6,18,18,18,16,14,12,10,8,8,8,8)&144.
\end{array}                                             \tag{3}
\]

The sums equal `4q(2q+1)`, but the increments are not constant.  Repeating
the calculation at different ambient pages gives exactly the same profile:

* `q=1` at `(s,v)=(2,1),(3,2),(4,3)` gives `(6,4,2)`;
* `q=2` at `(3,1)` and `(4,2)` gives `(8,10,8,6,4,4)`.

The `q=4` profile was computed at `(s,v)=(5,1)` modulo `101`; all
factorial denominators occurring in the finite window are units at this
prime.  It again has total `4q(2q+1)`.

Thus the profile depends on the arm depth `q`, not on the ambient `s` or
the Hermite level `v`, in the tested range.

There is already a stable closed part of (3).  Number the `3q` displayed
increments from `j=0`.  For every audited `q<=4`,

\[
 f_q(j)=2(3q-j)\quad(q\le j<2q),\qquad
 f_q(j)=2q\quad(2q\le j<3q).                         \tag{3a}
\]

These last `2q` terms contribute `5q^2+q`.  Consequently the first `q`
terms contribute exactly

\[
 4q(2q+1)-(5q^2+q)=3q(q+1).                         \tag{3b}
\]

This separates the profile into a stable arm tail (3a) and a weighted
spine head (3b).  Formula (3a) is presently an observed pattern, not yet
an all-order theorem, but it gives a more realistic induction target than
an equal-index rectangle.

The numbers match the canonical chart and flag counts exactly.  The
current chart has `4q+2` symbols, while the two flags from all strictly
shallower arms have

\[
 2\sum_{r=1}^{q-1}r=q(q-1)                           \tag{3c}
\]

directions.  Hence the first-band total can be rewritten as

\[
 q(4q+2)-q(q-1)=3q(q+1),                             \tag{3d}
\]

which is precisely (3b).  The middle band in (3a) has total
`q(3q+1)`, and the constant final band has total `2q^2`.  Thus

\[
 [q(4q+2)-q(q-1)]+q(3q+1)+2q^2
 =4q(2q+1).                                           \tag{3e}
\]

This suggests a concrete upper-bound proof: use the canonical unit arm
flags to remove the `q(q-1)` old directions in the first band, prove the
linear activation bound `2(3q-j)` in the middle band, and retain only the
`2q` terminal directions in the last band.  Each ingredient is a rank
upper bound, so no signed determinant or noncancellation is needed for
RGL; nonvanishing is used separately to obtain the matching head lower
bound.

## 2. Consequence for the proof

The total bound (1) remains exactly correct, but it cannot be proved by
declaring the raw chart to be a `2h by (h-1)` rectangle.  For example, at
`q=2` a canonical modular pivot basis of the 40-dimensional low image uses
only seven of the ten current chart types and has a highly nonuniform range
of source indices.  This is basis evidence, not an invariant obstruction
to another Popov gauge, but it rules out treating the existing coordinates
as the desired rectangle.

The appropriate invariant is the **total weighted Forney degree**.  The
arm flags may redistribute individual indices by unimodular changes while
preserving their total.  Therefore the all-order target should be

\[
 \sum_i \nu_i\le4q(2q+1),                            \tag{4}
\]

for the low common-image Popov indices `nu_i`, rather than the stronger
coordinatewise claim `nu_i<=h-1` in the raw chart.

This correction matters: proving a false rectangular refinement would send
the argument back to the same naive packet failure already exhibited in
Note 1136.  The weighted degree (4), together with head independence, is
both sufficient and exactly matched by every audited page.
