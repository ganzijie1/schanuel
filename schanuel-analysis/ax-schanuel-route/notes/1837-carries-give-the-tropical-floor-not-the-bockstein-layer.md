# Note 1837. Carries give the tropical floor, not the Bockstein layer

## 1. Verdict

For the factorially normalized endpoint columns

\[
 C_{n,(i,j)}={1\over i!j!}D^n(U^iV^j)(0),
 \qquad U=e^{2t}-1,\quad V=-\log(1-t),               \tag{1.1}
\]

base-\(p\) carries have an exact but limited role.

* Kummer's theorem gives the precise valuation of each normalized
  **leading entry**.
* Entry valuations give a tropical lower bound for every minor.
* They do not determine the minor valuation unless the signed sum of
  minimum-cost matchings is nonzero modulo \(p\).
* Consequently neither carry-free matchings nor the maximum number of
  column carries determines the affine Bockstein failure layer.

There are endpoint-family counterexamples at very small degree.  For
\(p=5\), two normalized \(4\times4\) endpoint minors have identical
all-zero leading-carry data and tropical cost zero, but determinants
\(-2\) and \(20\).  At \((d,T,p)=(9,97,3)\), the maximum column carry
count is only two, whereas the affine target first fails on Bockstein
layer fourteen.

Thus Note 1835's digit decomposition correctly identifies the associated
graded obstruction.  An exact higher-lift theorem additionally needs a
noncancellation statement at every residual level.

## 2. The exact single-column theorem

The first nonzero normalized entry of column \((i,j)\) occurs in row
\(i+j\) and is

\[
 C_{i+j,(i,j)}=2^i{i+j\choose i}.                   \tag{2.1}
\]

For odd \(p\), \(2^i\) is a unit.  Kummer's theorem therefore gives

\[
 v_p(C_{i+j,(i,j)})
 =v_p{i+j\choose i}
 =\kappa_p(i,j),                                    \tag{2.2}
\]

where \(\kappa_p(i,j)\) is the number of carries in the base-\(p\)
addition of \(i\) and \(j\).  This is an exact all-degree theorem, not
finite evidence.

It proves that the associated-graded leading pivot is a unit precisely
for a carry-free pair.  It does not determine what happens after columns
with equal order have been eliminated.

## 3. Tropical determinant and the missing sign condition

Let \(A=(a_{rs})\) be any square integer matrix and define

\[
 \tau_p(A)=\min_{\sigma}
 \sum_r v_p(a_{r,\sigma(r)}),                        \tag{3.1}
\]

where terms containing a zero entry have infinite cost.  Expanding the
determinant gives

\[
 v_p(\det A)\ge\tau_p(A).                            \tag{3.2}
\]

For every minimum-cost permutation \(\sigma\), write

\[
 u_\sigma=
 p^{-\tau_p(A)}\prod_ra_{r,\sigma(r)}\pmod p.
\]

Then equality in (3.2) holds if and only if

\[
 \sum_{\sigma:\,\mathrm{cost}(\sigma)=\tau_p(A)}
 \operatorname {sgn}(\sigma)u_\sigma\ne0\pmod p.   \tag{3.3}
\]

This is the precise bridge from carry matching to a Smith valuation.
A unit perfect matching proves only \(\tau_p(A)=0\); equation (3.3) is
the additional noncancellation condition.  If the sum vanishes, its
quotient by \(p\) supplies the first residual/Bockstein matrix, and the
same question repeats at the next level.

## 4. A minimal endpoint cancellation

At \(p=5\), take the two column sets

\[
 S_0=((0,0),(0,1),(0,2),(1,0)),
 \qquad
 S_1=((0,0),(0,1),(1,0),(1,1)).                    \tag{4.1}
\]

For rows \(0,1,2,3\), their normalized matrices are

\[
 C_{S_0}=
 \begin{pmatrix}
 1&0&0&0\\
 0&1&0&2\\
 0&1&1&4\\
 0&2&3&8
 \end{pmatrix},
 \qquad \det C_{S_0}=-2,                            \tag{4.2}
\]

and

\[
 C_{S_1}=
 \begin{pmatrix}
 1&0&0&0\\
 0&1&2&0\\
 0&1&4&4\\
 0&2&8&18
 \end{pmatrix},
 \qquad \det C_{S_1}=20.                            \tag{4.3}
\]

Every pair \((i,j)\) in both sets is carry-free in base five.  Both
matrices have a unit perfect matching, so

\[
 \tau_5(C_{S_0})=\tau_5(C_{S_1})=0.                 \tag{4.4}
\]

Nevertheless

\[
 v_5(\det C_{S_0})=0,
 \qquad v_5(\det C_{S_1})=1.                        \tag{4.5}
\]

Thus the existence of a unit perfect matching does not determine the
determinant valuation; the signed unit weights in (3.3) matter.

## 5. Carry-free affine failure

The failure persists for the special inverse target, not only for an
arbitrary minor.  Take \(d=2,T=9\).  For each

\[
 p\in\{73,5807\},                                    \tag{5.1}
\]

all additions \(i+j\), \(0\le i,j\le2\), are carry-free.  Yet exact
modular ranks give

\[
 \operatorname {rank}_{\mathbf F_p}J_{2,9}=8,
 \qquad
 \operatorname {rank}_{\mathbf F_p}[J_{2,9}\mid q]=9. \tag{5.2}
\]

Hence the affine target fails already at Bockstein layer one, and

\[
 73\cdot5807\mid c(2,9).                             \tag{5.3}
\]

This is a strict counterexample to any rule asserting that carry-free
leading columns force affine saturation.

## 6. Maximum carries do not predict lift depth

For the shallow local obstructions recorded in Note 1831, the finite
coincidence

\[
 k_{\rm fail}=1+max_{0\le i,j\le d}\kappa_p(i,j)   \tag{6.1}
\]

holds in the six cases

\[
 (d,T,p)=(4,21,3),(5,28,3),(6,37,3),(7,46,3),
 (8,66,5),(9,92,7).                                  \tag{6.2}
\]

It is not a theorem.  At the first \(3\)-primary obstruction for
\(d=9\), one has

\[
 \max_{i,j\le9}\kappa_3(i,j)=2,                    \tag{6.3}
\]

but the local diagonalization at \(T=97\) gives

\[
 e_{\max}=15,\qquad b=13,
 \qquad k_{\rm fail}=14.                            \tag{6.4}
\]

The extra depth comes from successive cancellations in residual
Bockstein matrices.  It cannot be read from the original leading
carry count.

## 7. Correct proof target

A carry-based proof of affine saturation needs more than Hall matching.
At each digit level it must establish both:

1. a minimum-cost matching in the residual valuated matrix;
2. nonvanishing modulo \(p\) of the signed sum of all minimum-cost
   matching weights.

If the sum vanishes, one must explicitly construct the divided residual
matrix and repeat.  Equivalently, the desired theorem is a
**noncancelling multi-level carry matching theorem**.  Note 1835 supplies
the digit algebra; equation (3.3) identifies the missing determinant
condition.

Even such a theorem would settle local affine saturation only.  The
Archimedean short-lift issue isolated in Note 1836 remains separate.

## 8. Exact audit

Run

    python tools/check-note1837-carry-tropical-bockstein.py

The checker verifies Kummer's formula, the two endpoint minors
(4.2)--(4.5), the carry-free large-prime affine failures, the six shallow
coincidences, and the layer-fourteen counterexample.
