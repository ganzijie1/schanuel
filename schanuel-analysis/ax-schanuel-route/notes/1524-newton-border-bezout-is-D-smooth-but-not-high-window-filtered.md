# Newton-border Bezout is \(D\)-smooth but not high-window filtered

## 1. Goal and outcome

Let
\[
A_D=\mathbf Z[1/D!],\qquad
Q_s(K)=\prod_{k=0}^s(K-k)^{D-s+1}.
\]
Notes 1483 and 1522 suggest constructing a non-coordinate right inverse
for the primitive normal matrix by gluing neighbouring central fibres.
This note proves the required integral Bezout statement for every pair
of fibres and extends the exact Smith evidence through \(D=26\).

The result is positive but not yet a full all-\(D\) right inverse:
pairwise border gluing introduces no prime larger than \(D\), but its
canonical Bezout coefficients do not preserve the
\(h=\lceil D^{2/3}\rceil+1\) high-window filtration.  The monic border
relations \(G_v\) must supply an additional filtered cancellation.

## 2. Exact gcd/lcm boundary formula

Put
\[
P_s(K)=\prod_{k=0}^s(K-k).
\]
For \(0\le s<t\le D\),
\[
\gcd(Q_s,Q_t)=P_s^{D-t+1},
\]
and hence
\[
{Q_s\over\gcd(Q_s,Q_t)}=P_s^{t-s},\qquad
{Q_t\over\gcd(Q_s,Q_t)}
=\left(\prod_{j=s+1}^t(K-j)\right)^{D-t+1}.
\tag{2.1}
\]
The two quotient factors have disjoint integral root sets.  Their
resultant is
\[
\prod_{i=0}^s\prod_{j=s+1}^t
(j-i)^{(t-s)(D-t+1)}.
\tag{2.2}
\]
Every difference \(j-i\) lies between \(1\) and \(D\).  Thus (2.2) is a
unit in \(A_D\), and the two boundary quotients generate the unit ideal
in \(A_D[K]\).

This proves an all-degree statement:

> Every pairwise Newton-fibre overlap admits a Bezout contraction over
> \(A_D\); no overlap can create a new prime larger than \(D\).

For adjacent fibres the formula is particularly transparent:
\[
{Q_s\over\gcd(Q_s,Q_{s+1})}=P_s,\qquad
{Q_{s+1}\over\gcd(Q_s,Q_{s+1})}
=(K-s-1)^{D-s}.
\tag{2.3}
\]
These are the two boundary pieces exchanged in the monic Newton
construction of Note 1483.

## 3. Relation with the monic border relations

The relations
\[
G_v=\sum_{q=v}^Dc_q(K)B_q(S)
\]
of Note 1483 are built by monic division by \(Q_{\sigma_w}\).  Every
Newton denominator \(B_w(\sigma_w)\) is a product of nonzero differences
of integers in \([0,D]\), and is therefore a unit in \(A_D\).
Equations (2.1)--(2.3) show the same fact on overlaps: transition between
any two fibre presentations is \(D\)-smooth.

Consequently, if a filtered right inverse can be assembled from the
\(G_v\), its coefficients automatically lie in \(A_D\).  The remaining
problem is filtration, not arithmetic denominators.

## 4. Why ordinary Bezout does not finish the proof

For adjacent fibres write \(z=K-(s+1)\).  The inverse of \(P_s\) modulo
\(z^{D-s}\) is the truncation of
\[
{1\over P_s(s+1+z)}
={1\over(s+1)!}\prod_{a=1}^{s+1}(1+z/a)^{-1}.
\tag{4.1}
\]
Its coefficient of \(z^n\) is
\[
{(-1)^n\over(s+1)!}
h_n(1,1/2,\ldots,1/(s+1)),
\]
which is nonzero for every \(n\).  Therefore the unique reduced Bezout
coefficient has degree exactly
\[
D-s-1.
\tag{4.2}
\]
For a central fibre this is about \(D/2\), whereas the high-window depth
is only \(D^{2/3}+O(1)\).  For large \(D\), the bare Bezout multiplier
therefore traverses more filtration levels than the available high
window.

This is a precise obstruction to the simplest proof:

* pairwise comaximality proves unfiltered CRT gluing over \(A_D\);
* it does not prove that the gluing preserves the high Ferrers quotient;
* degree-nonincreasing reduction by the full monic \(G_v\) system may
  cancel this excess, but that cancellation has not yet been shown to
  intertwine the primitive normal rows.

Thus the border lemma is necessary arithmetic input, not by itself the
desired right inverse.

## 5. Extended exact Smith evidence

At
\[
h=\lceil D^{2/3}\rceil+1,\qquad T=\tau_D-h,
\]
the exact Newton--CRT top matrix was computed, its common denominator
cleared, and row \(r\) divided by
\[
M_{T,r}^{>D}=\prod_{\substack{p>D\\pr<T}}p.
\]
For every
\[
11\le D\le26,
\]
both of the following integers have no prime factor larger than \(D\):

1. the product of all Smith invariants, i.e. the gcd of maximal minors;
2. the product of the first \(R-1\) Smith invariants, i.e. the
   \((R-1)\)-st determinantal divisor.

Hence the primitive maximal and adjacent determinantal ideals are units
over \(A_D\) throughout this range.  No counterexample has appeared.
The largest audited matrices are \(6\times68\).

The first Smith invariants themselves reflect the boundary arithmetic;
for example they include
\[
323=17\cdot19,\qquad 7429=17\cdot19\cdot23,
\]
only when these primes are at most the corresponding \(D\).  Forced
primes larger than \(D\) have disappeared exactly as intended.

## 6. Current all-\(D\) target

The computational evidence supports:

\[
\operatorname {Fitt}_0(\operatorname {coker}\overline C_{D,T})A_D=A_D,
\qquad
I_{R-1}(\overline C_{D,T})A_D=A_D.
\]

What is proved for all \(D\) is that every Newton overlap required to
construct such a right inverse is already a unit overlap over \(A_D\).
What remains is a filtered compatibility theorem:

> Apply the degree-nonincreasing monic reductions \(G_v\) to the local
> Bezout contractions and prove that the resulting homotopies preserve
> the high-window quotient and the primitive normal row filtration.

This formulation isolates the missing step without returning to a fixed
coordinate minor.  A proof should use the full triangular \(G_v\)
recursion; pairwise gcd/lcm alone cannot supply the needed degree control.

The checker
tools/check-newton-border-bezout-and-primitive-smith.py verifies the
gcd/lcm/resultant formulas, constructs symbolic adjacent Bezout
identities, confirms the exact degree obstruction (4.2), and recomputes
the finite Smith certificates.  Its exact range can be extended with
the exact-through option.
