# The endpoint pair has a minimal three-axis jet degeneracy

## 1. The pair that must actually be tested

Put

\[
 U(t)=e^{2t}-1,\qquad V(t)=-\log(1-t).
\tag{1.1}
\]

These are the endpoint-adapted functions in Note 1822.  They must not be
identified with the inverse pair `e^t-1, log(1+t)` of Note 1818.  In
particular, the inverse-Riordan reduction to a concatenated `[Q,Q^2]` minor
does not apply to (1.1).

For a finite lower set `S` in `N^2`, ordered lexicographically by `(a,j)`,
define

\[
 W_{U,V}(S)=\det\left(D^r(U^aV^j)(0)\right)_{
 0\le r<|S|,\ (a,j)\in S}.
\tag{1.2}
\]

The exact integer entry formula used below is

\[
 D^r(U^aV^j)(0)=
 \sum_{i=0}^a(-1)^{a-i}{a\choose i}
 \sum_{n=j}^r {r\choose n}(2i)^{r-n}j!{n\brack j},
\tag{1.3}
\]

where the bracket is an unsigned Stirling number of the first kind.  Thus
all modular certificates below are reductions of one specified integer
determinant.

## 2. The two-dimensional evidence is nonzero

For the complete rectangles

\[
 R_d=\{(a,j):0\le a,j\le d\},\qquad |R_d|=(d+1)^2,
\tag{2.1}
\]

exact elimination for `d=0,...,4` gives the following signs and bit lengths.

| `d` | size | sign | bit length |
|---:|---:|:---:|---:|
| 0 | 1 | `+` | 1 |
| 1 | 4 | `+` | 5 |
| 2 | 9 | `-` | 43 |
| 3 | 16 | `+` | 196 |
| 4 | 25 | `-` | 600 |

The first values are

\[
 W(R_0)=1,\quad W(R_1)=20,\quad
 W(R_2)=-4445029007360.
\tag{2.2}
\]

For `d=0,...,12`, hence through size `169`, the determinant is nonzero
modulo each of `1000000007` and `1000000009`.  In particular this proves
that every one of these integer determinants is nonzero.  The residues for
the requested range `d=0,...,8` are

```text
d : (mod 1000000007, mod 1000000009)
0 : (1, 1)
1 : (20, 20)
2 : (971023762, 971032654)
3 : (57663965, 381637916)
4 : (795975762, 340681623)
5 : (18401461, 896875549)
6 : (956868862, 423827723)
7 : (17872000, 677717786)
8 : (371416117, 357309197)
```

All two-dimensional componentwise lower sets of sizes at most `30` were
also enumerated and checked by exact integer determinants; none vanished.
There are `p(n)` such sets at size `n`, so this checks 5604 shapes at size
30 alone.  A further deterministic random-growth scan checked 200 lower
sets at each size `40,60,80,100` modulo both primes, with no double zero.
These are finite certificates, not an all-order theorem.

## 3. The smallest three-axis extension is exactly singular

Adding the ordinary-power axis changes the answer immediately.  In the
canonical order `1,t,V,U`, the derivative matrix through order three is

\[
 \begin{pmatrix}
 1&0&0&0\\
 0&1&1&2\\
 0&0&1&4\\
 0&0&2&8
 \end{pmatrix},
\tag{3.1}
\]

and hence

\[
                    W(1,t,V,U)=0.                 \tag{3.2}
\]

Equivalently, this is the exact jet relation

\[
             U-4V+2t=O(t^4).                      \tag{3.3}
\]

This is already the full three-dimensional simplex of degree one for the
columns `t^kU^aV^j`.  Consequently the analogue of the fully mixed
lower-set conjecture from Note 1818 is false for the endpoint pair (1.1),
at the first nontrivial simplex.

The cancellation is special to the scale `2`, not a floating-point
accident.  For

\[
 U_\lambda=e^{\lambda t}-1
\tag{3.4}
\]

the same exact derivative determinant is

\[
 W(1,t,V,U_\lambda)=\lambda^2(\lambda-2).
\tag{3.5}
\]

Thus the endpoint value `lambda=2` is precisely a root.  There are further
axis degeneracies; for example the tail determinant for `A=3,J=1,K=2`
contains the same factor,

\[
 {\lambda^{12}(\lambda-2)(2\lambda^2-7\lambda+10)\over4800}.
\tag{3.6}
\]

The minimal counterexample (3.2) is already decisive.

## 4. Why the `[Q,Q^2]` proof does not generalize

Let

\[
 Q_{n,j}=[t^n]V^j={j!\over n!}{n\brack j},\qquad
 P^{(\lambda)}_{n,a}=[t^n]U_\lambda^a
 ={a!\lambda^n\over n!}\left\{{n\atop a}\right\}.
\tag{4.1}
\]

After expanding the columns `1,t,...,t^K`, the three-axis determinant
reduces to a consecutive-row concatenated minor of

\[
                       [Q_{*,1..J},P^{(\lambda)}_{*,1..A}].
\tag{4.2}
\]

Both blocks separately are totally nonnegative Stirling matrices.  This
does not make their concatenation totally nonnegative or even nonsingular:
for `A=J=K=1`, its relevant two by two minor is

\[
 \det\begin{pmatrix}1/2&\lambda^2/2\\1/3&\lambda^3/6\end{pmatrix}
 ={\lambda^2(\lambda-2)\over12}.
\tag{4.3}
\]

At `lambda=2` it vanishes.  In Note 1818, inverse substitution changed the
second block into `Q^2` and supplied a same-network Cauchy--Binet proof.
Here the two unrelated Stirling blocks in (4.2) have no such protection.

## 5. Consequence for the proof route

The endpoint pair remains viable for packets indexed only by `(a,j)`: the
rectangle and Ferrers computations above give substantial exact evidence,
although no all-order proof.  It cannot be combined with an independent
ordinary-power axis under a blanket Wronskian-nonvanishing assertion.
Any argument needing `t^kU^aV^j` must either remove the singular directions,
use nonconsecutive derivative rows, or prove that its chosen shape avoids
the jet relation (3.3).  Dimension counting alone does not do this.

Run

```text
python tools/check-note1824-endpoint-pair.py
```

for the requested rectangle range, exact small Ferrers scan, and the
symbolic counterexample.  Add `--extended` to reproduce rectangles through
`d=12`, all lower sets through size `30`, and the larger random scan.
