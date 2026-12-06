# Factorial packets are labelled flagged-Schur orbit sums

## 1. Exterior and Schur expansion

Retain Note 1877 and put \(N=2D+k\).  For \(r,j\ge0\), let
\[
 b_{r,j}=J_N\left({g^r\over r!}{V(g)^j\over j!}\right).
\]
Its \(n\)-th entry is
\[
 (b_{r,j})_n={n\choose r}\left[{n-r\atop j}\right],    \tag{1.1}
\]
where the bracket is an unsigned Stirling number of the first kind.  Thus
each exponential block in the reduced alternant is
\[
 C_j(\lambda)=\sum_{r\ge0}\lambda^r b_{r,j}.            \tag{1.2}
\]
Expanding the wedge of the \(C_j\)'s expresses \(W_{D,k}\) as a sum of
Plücker coordinates \(\det[b_{r_c,j_c}]\).  Straightening after division
by the collision divisor gives the corresponding flagged-Schur expansion;
its underlying minors obey the usual Plücker relations and may be
organized by Giambelli determinants.

For mixed multiplicities there is a particularly economical ordinary
Schur form.  Translation invariance and interchange of the two blocks of
size \(D\) imply that, with
\(u=\lambda_0-\lambda_2\), \(v=\lambda_1-\lambda_2\),
\[
 \tau_{D,k}(\lambda)=
 \sum_{r\ge s\ge0}c^{D,k}_{r,s}s_{(r,s)}(u,v),
 \qquad c^{D,k}_{r,s}\in\mathbf Z.                     \tag{1.3}
\]
These \(c_{r,s}\) are integral straightened Plücker packets, not individual
minors.  At \((\lambda_0,\lambda_1,\lambda_2)=(0,x,2x)\),
\[
 P_{D,k,m}=(-1)^m\sum_{r+s=m}c^{D,k}_{r,s}s_{(r,s)}(2,1),
\]
and the two-variable bialternant gives
\[
 s_{(r,s)}(2,1)=2^s(2^{r-s+1}-1).                      \tag{1.4}
\]
Thus the exact factorial lemma is
\[
 v_2\left(m!\sum_{r+s=m}c^{D,k}_{r,s}
 2^s(2^{r-s+1}-1)\right)\ge k(D-1).                   \tag{1.5}
\]
Formula (1.4) isolates the problem: terms with large second part already
pay powers of two, while the low-second-part shapes must cancel through
Giambelli relations.  This is the precise point at which a \(2\)-core/
\(2\)-quotient or rim-hook involution could enter.

For example, when \((D,k)=(2,1)\), the translated reduced alternant is
\[
 2s_\varnothing+2s_{(1)}-s_{(2)}+4s_{(1,1)}+s_{(3)}
 -2s_{(2,1)}+s_{(3,1)}-3s_{(2,2)}.                    \tag{1.6}
\]
This already shows why shape-by-shape divisibility is false.

## 2. The exactly labelled Leibniz packet

Let \({\cal C}\) be the \(D+k\) nonconstant columns.  For a weak
composition \(e=(e_c)_{c\in{\cal C}}\) of \(m\), put
\[
 B(e)=\det\left[b_{0,j}; b_{e_{1,j}+1,j};
 b_{e_{2,j}+2,j}\right].                              \tag{2.1}
\]
Then differentiation of the determinant gives the exact identity
\[
 m!P_{D,k,m}=m!\sum_{|e|=m}
 \left(\prod_{j<k}(2^{e_{2,j}+1}-1)\right)B(e).        \tag{2.2}
\]

The factor \(m!\) has a literal labelled interpretation.  Distribute the
labels \([m]\) among the columns and linearly order the labels inside each
block.  A block of size \(e_c\) has \(e_c!\) internal orders, so every
composition has
\({m!\over\prod e_c!}\prod e_c!=m!\) labelled lifts.  In addition:

* (1.1) chooses an \(r\)-subset of a row set and a permutation of the
  complement with exactly \(j\) cycles;
* \(2^{e+1}-1\) chooses a nonempty subset colour on the square-layer
  block;
* the determinant permutation supplies the sign.

Consequently \(m!P_{D,k,m}\) is the signed cardinality of a completely
explicit finite labelled species.  The factorial/Hurwitz lemma asks that
this signed cardinality be divisible by \(2^{a}\), \(a=k(D-1)\).

## 3. A sign-preserving free action is impossible

The most direct hope is a free action of
\(G=(\mathbf Z/2)^a\) preserving determinant sign.  It already fails at
\((D,k,m)=(3,2,1)\), the lexicographically first obstruction among the
degree-one packets.  Exact
enumeration of the labelled species gives
\[
 \#(+)=26047726584,\qquad \#(-)=26047726536.            \tag{3.1}
\]
Both are congruent to \(8\pmod {16}\), whereas their difference is
\[
 48\equiv0\pmod {16}.                                  \tag{3.2}
\]
Thus neither sign class can be a union of free sign-preserving
\(G\)-orbits.  The divisibility is genuinely a cancellation between the
two residual sign classes.  This is stronger than Note 1877's termwise
counterexample.

## 4. The stabilizer-stratified orbit-sum target

A viable action must permit stabilizers and sign-changing pairings.
For an action of \(G=(\mathbf Z/2)^a\), stratify constant-sign orbits by
stabilizer rank \(h\).  Such an orbit has size \(2^{a-h}\).  The signed
orbit decomposition is divisible by \(2^a\) exactly when
\[
 \boxed{\sum_{h=0}^a{N_h^+-N_h^-\over2^h}\in\mathbf Z.} \tag{4.1}
\]
Here \(N_h^\pm\) counts the positive/negative orbits with stabilizer rank
\(h\).  A clean stratumwise sufficient target is
\[
 \boxed{N_h^+-N_h^-\equiv0\pmod {2^h}\quad(0\le h\le a).} \tag{4.2}
\]
Orbits on which a fixed-point-free generator reverses determinant sign
have signed sum zero and may be removed first.

The natural prospective generators are the \(k(D-1)\) binary collision
toggles between the \(D\)-block and the truncated \(k\)-block.  Their
stabilizers are expected to be recorded by binary carries in the ordered
label-block sizes together with intersections of the associated
Lindström paths.  Hence the next precise combinatorial task is not a free
action: it is to construct these toggles and prove (4.2), with path
intersections/carries furnishing the missing \(h\) sign pairings.  This
is compatible with the power-of-two support derived in Note 1877.

## 5. Status and audit

Equations (1.1)--(2.2) and the orbit identity (4.1) are exact.  The proposed
collision-toggle action and its stabilizer classification are not yet
constructed, so the factorial/Hurwitz lemma remains open.  The key advance
is that ordinary free divisibility has been ruled out and replaced by a
sharp orbit-sum statement that explains exactly where signed cancellation
must occur.

Run `python tools/check-note1885-labelled-schur-orbits.py`.  It checks the
Schur expansion, labelled packet identity, signed-species counts, minimal
free-action obstruction, and the abstract stabilizer ledger.
