# Note 1551. Layerwise Sylvester resultants fail after the high-window projection

## 1. Outcome

The full triangular Newton presentation does give a parameterized family of
Sylvester--Bezout contractions before the Ferrers cutoff.  Every determinant
of those fibre-overlap Sylvester blocks is a unit in

\[
 A_D=\mathbf Z[1/D!].
\]

However, taking the high-window flag subresultant destroys this conclusion.
Even after dividing **every** transported column by its complete integral
content, the first-difference block has a residual prime

\[
                         D=4,qquad p=11>D.             \tag{1.1}
\]

This is the smallest such example.  Thus the proposed assertion that all
large primes arise only from forced first-Bockstein column contents is false.
The obstruction is an intersection determinant created by projection and
cross-fibre cancellation.

## 2. The untruncated Sylvester blocks

Put

\[
 Q_s(K)=\prod_{k=0}^s(K-k)^{D-s+1}.
\]

For `s<t`, divide the two fibre equations by their gcd.  The relatively
prime boundary pieces are

\[
 A_{s,t}=\prod_{k=0}^s(K-k)^{t-s},
\qquad
 B_{s,t}=\prod_{k=s+1}^t(K-k)^{D-t+1}.               \tag{2.1}
\]

Their Sylvester determinant is

\[
 \operatorname {Res}(A_{s,t},B_{s,t})
 =\prod_{i=0}^s\prod_{j=s+1}^t
 (j-i)^{(t-s)(D-t+1)}.                               \tag{2.2}
\]

Every factor `j-i` lies in `[1,D]`.  Hence (2.2) is an `A_D`-unit for all
parameters.  These pairwise contractions assemble along the triangular
relations

\[
 G_v=\sum_{w\ge v}c_{v,w}(K)N_w(S),
 \qquad c_{v,v}=Q_{s_v}.                              \tag{2.3}
\]

The vertical Newton denominators are again products of differences among
integers in `[0,D]`.  Therefore the **complete**, untruncated Sylvester
complex has no vertical prime larger than `D`.

## 3. Incorporating the complete horizontal difference

For horizontal level `r`, the exact transported column is obtained by

\[
 K^qN_v(S)longmapsto
 \operatorname {NF}_{G^{(D-r)}}
 \left(\Delta_K^rK^q\cdot
        N_v(S)\big|_{s_u\mapsto s_u+r}\right).        \tag{3.1}
\]

Write `R_(D,r)` for the full triangular reduction and `pi_H` for projection
to the target high Ferrers window.  The actual layerwise matrix is

\[
 \mathcal T^H_{D,r}
 =\pi_H R_{D,r}\Delta_K^r\iota_H.                    \tag{3.2}
\]

In the binomial basis, horizontal difference itself is a shift:

\[
 \Delta_K^r{K\choose n}={K\choose n-r}.              \tag{3.3}
\]

Returning to the monomial/Hasse lattice introduces the familiar integer
contents.  Let `cont(c)` denote the gcd of all coordinates of a column of
(3.2), and define the maximally primitive layer by

\[
 \overline{\mathcal T}^H_{D,r}(:,c)
 ={\mathcal T^H_{D,r}(:,c)\over\operatorname {cont}(c)}. \tag{3.4}
\]

This divides more aggressively than merely removing a predicted forced
content.  Therefore any large prime remaining in a maximal-minor gcd of
(3.4) cannot be blamed on an individual Bockstein column.

## 4. The minimal obstruction `D=4,p=11`

At `(D,r)=(4,1)`, the maximally primitive high block has shape

\[
                         17\times20                   \tag{4.1}
\]

and full row rank over `Q`.  Its Smith invariants are

\[
\begin{split}
1^{12},\ 2,\ 6,\ 36,\ 72,\ 28512,
\qquad
28512=2^5 3^4 11.                                    \tag{4.2}
\end{split}
\]

Consequently the large-prime part of its maximal determinantal divisor is
exactly `11`.  The complete pre-primitive column contents are

\[
 5,1,7,2,2,5,1,7,1,1,1,1,1,1,1,1,4,4,4,4.          \tag{4.3}
\]

In particular no column content is divisible by `11`.  Nor can `11` come
from a vertical resultant, by (2.2).

Modulo `11`, the rank is `16`, and the unique left relation is supported on
the first four target cells

\[
 (q,v)=(2,0),(3,0),(4,0),(5,0):
\qquad (4,10,5,1).                                   \tag{4.4}
\]

Its resonance polynomial

\[
                         4+10Z+5Z^2+Z^3               \tag{4.5}
\]

has no root in `F_11`.  Thus this is not a hidden single-node resultant or
a distinguished-value resonance.  It is a genuine flag-subresultant of the
projected triangular reduction.

For `D=2,3` the corresponding primitive maximal determinantal divisors are
`D`-smooth.  Hence (4.1)--(4.5) give the minimal obstruction to the proposed
layerwise certificate.

## 5. Higher levels do not repair the layerwise theorem

Two further exact facts occur at `D=8`.

First,

\[
 \overline{\mathcal T}^H_{8,1}:
 \mathbf Z^{28}\longrightarrow\mathbf Z^{29}
\]

has characteristic-zero rank only `27`.  No nonzero maximal layerwise
resultant exists at all.

Second, the next block

\[
 \overline{\mathcal T}^H_{8,2}in\operatorname {Mat}_{28\times28}(\mathbf Z)
\]

is nonsingular, but after removing primes at most `8` its determinant is

\[
\begin{split}
&69351371810780959777365899824845875935395355450125039666069162176144\\
&41275844949468163410762766332726948438400541316860461454632963438692\\
&72439428042071588251248305758842541449,                              \tag{5.1}
\end{split}
\]

which is divisible by `11` and `13` and by much larger primes.  Some raw
columns do have `11`- or `13`-content, but (5.1) is computed **after every
such column content has been divided out completely**.  Thus replacing the
first difference by a higher difference does not yield a uniformly
`D`-smooth layerwise Sylvester determinant.

## 6. Why the ordinary resultant argument breaks

Before projection, the Bezout identities from (2.2) may use coefficients
across the entire degree flag.  The map `pi_H` in (3.2) discards their low
parts.  Monic `G_v` reduction can then move different discarded terms into
the same retained cell.  Maximal minors of the retained block are sums of
products of the `D`-smooth transition coefficients; their **numerators**
can have arbitrary new prime divisors.

This distinction is elementary but decisive:

\[
 \text{unit determinant of the complete Sylvester complex}
 \not\Rightarrow
 \text{unit flag subresultant after projection}.      \tag{6.1}
\]

The residual `11` in (4.2) is the first exact instance of (6.1).

## 7. Correct remaining target

A parameterized proof can no longer be layerwise.  It must combine:

1. several horizontal levels `r` simultaneously;
2. the off-diagonal terms of the triangular `G_v` relations;
3. the low-to-high correction created before projection; and
4. primitive saturation before taking the final Fitting ideal.

Algebraically, the appropriate object is a block Popov/Schreyer basis or a
block subresultant for the full difference bicomplex, not the product of
the resultants of its individual rows.  Such a block identity could allow
the residual primes of one level to be killed by cofactors from another,
as the seventh column kills the `D=21,p=23` central resonance.  No
all-`D` block identity is proved here.

What is now proved is the sharp negative statement:

> Vertical Newton resultants are `D`-smooth for all `D`, but primitive
> high-window layerwise subresultants are not.  The first residual large
> prime is `(D,r,p)=(4,1,11)`, before any asymptotic issue.

`tools/check-layerwise-newton-sylvester-obstruction.py` verifies (2.2), the
complete Smith certificate (4.2)--(4.5), the finite first-layer profile,
and both `D=8` obstructions.
