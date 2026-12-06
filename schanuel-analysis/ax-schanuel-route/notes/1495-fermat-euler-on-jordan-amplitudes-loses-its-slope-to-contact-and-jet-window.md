# Note 1495. Fermat--Euler on Jordan amplitudes loses its slope to contact and the jet window

## 1. Question and answer

The candidate operator is
\[
        Q_p(D)=D^p-D.
\]
On pure exponentials \(e^{jz}\), with \(0\leq j<p\), Fermat gives
\(Q_p(D)e^{jz}\equiv0\pmod p\).  This looks like a source of a large-prime
Smith slope.  There are two independent obstructions.

1. If a function already has contact \(T\), homogenizing the operator to
   differential order \(T\) deletes the lower term:
   \[
       (D^{T-p}Q_p(D)f)(0)=f^{(T)}(0).
   \]
   The Fermat difference has disappeared.
2. On an exponential *Jordan* block, the congruence is not zero.  It is the
   nilpotent lowering map.  Consequently almost all Smith directions are
   \(p\)-units on an arbitrary saturated sublattice; on the actual contact
   lattice, once \(T\ge s+1\), **every** Smith direction is a \(p\)-unit.

The first genuine Fermat difference can be retained only by keeping a jet
window of width at least \(p\).  Its exact band matrix is a forest incidence
matrix and has Smith factors all equal to one.  Thus the window itself
creates no arithmetic gain.  In the terminal rectangular regime, where both
the frequency range and the amplitude multiplicity grow, \(Q_p\) cannot give
a positive slope on a positive-density part of the subterminal kernel.

This is a theorem for the exact one-variable exponential-polynomial model,
not numerical evidence.  A projection onto the small semisimple quotient
necessarily leaves the high-contact lattice: the two spaces have zero
intersection modulo every \(p>s\) once \(T\ge s+1\).  A block-dependent or
matrix-valued projection remains a logically new input, but it must rebuild
contact as well as pay the jet-window cost.

## 2. Integral Jordan model and raw jets

Put
\[
 E_{s,m}=\bigoplus_{j=0}^{s}\bigoplus_{a=0}^{m-1}\mathbb Z e_{j,a},
 \qquad e_{j,a}(z)=\frac{z^a}{a!}e^{jz}.
\]
In the ordered basis \(e_{j,0},\ldots,e_{j,m-1}\), differentiation is
\[
        D=jI+N,\qquad Ne_{j,a}=e_{j,a-1},\quad Ne_{j,0}=0.
\]
The \(n\)-th raw jet is the integral row
\[
 A_n(j,a)=D^ne_{j,a}(0)=\binom na j^{n-a},                  \tag{2.1}
\]
with the usual convention that it is zero for \(a>n\).

For \(T\geq0\), define the contact lattice
\[
 K_T=\ker_{\mathbb Z}(A_0,\ldots,A_{T-1})\subset E_{s,m}.
\]
It is saturated: it is the kernel of a homomorphism from a free abelian
group to the torsion-free group \(\mathbb Z^T\).  Hence reduction gives an
injection
\[
             K_T/pK_T\hookrightarrow E_{s,m}/pE_{s,m}.       \tag{2.2}
\]
This point is essential; counting a convenient nonsaturated family of
integer kernel vectors would not determine the Smith slopes.

## 3. Contact erases the homogenized Fermat subtraction

Write \(u_n=A_nf=f^{(n)}(0)\).  For every \(r\geq0\),
\[
       (D^rQ_p(D)f)(0)=u_{r+p}-u_{r+1}.                       \tag{3.1}
\]
If \(f\in K_T\) and \(T\geq p\), then at the homogeneous order \(T\),
\[
 (D^{T-p}Q_p(D)f)(0)=u_T-u_{T-p+1}=u_T.                      \tag{3.2}
\]
Thus the operation relevant to a fixed contact order is exactly the next raw
jet, not a Fermat difference.

More precisely, for
\(r=T-p,T-p+1,\ldots,T-2\), equation (3.1) returns successively
\[
             u_T,u_{T+1},\ldots,u_{T+p-2}.                   \tag{3.3}
\]
Only at \(r=T-1\) does one see the first genuine difference
\[
             u_{T+p-1}-u_T.                                  \tag{3.4}
\]
So there is a sharp dichotomy.  Raising the contact condition by \(p-1\)
again kills one side of the subtraction; retaining both sides requires the
whole high-jet window \(u_T,\ldots,u_{T+p-1}\).

## 4. Exact band matrix of a retained window

Let \(h=p-1\), retain
\(U=(u_T,\ldots,u_{T+L-1})\), and record every genuine difference contained
in that window.  The resulting matrix is
\[
 C_{L,h}=\bigl(e_{a+h}^{\mathsf T}-e_a^{\mathsf T}\bigr)_
                  {0\leq a<L-h}.                             \tag{4.1}
\]

### Proposition 4.1

For \(L>h\), \(C_{L,h}\) has rank \(L-h\), and all its nonzero Smith
invariants are one.

### Proof

Split the vertices \(0,\ldots,L-1\) by their residue modulo \(h\).  In each
residue class, (4.1) is the oriented incidence matrix of a path.  Their
disjoint union is a forest with \(L\) vertices, \(h\) components, and
\(L-h\) edges.  A forest incidence matrix has full row rank and is totally
unimodular (delete one vertex column in each component to obtain a triangular
minor with determinant \(\pm1\)).  Hence every nonzero Smith invariant is
one. \(\square\)

In particular, banding the jets does not manufacture any \(p\)-divisibility.
The first difference costs \(p-1\) extra jet levels, while the band matrix
has zero \(p\)-content.  Even in a semisimple sector, the crude gain per
added jet level is at most \(\log p/(p-1)\), before coefficient-height and
projection costs.

## 5. The Jordan congruence and saturated Smith theorem

### Theorem 5.1 (Fermat--Jordan congruence)

Let \(p\) be prime, \(p>s\), and \(p\geq m\).  On \(E_{s,m}\otimes\mathbb F_p\),
\[
                 Q_p(D)=D^p-D=-N.                            \tag{5.1}
\]
Consequently
\[
 \operatorname{rank}_{\mathbb F_p} Q_p=(s+1)(m-1),\qquad
 \dim_{\mathbb F_p}\ker Q_p=s+1.                             \tag{5.2}
\]

### Proof

On the \(j\)-th block, \(D=jI+N\).  The two summands commute, so in
characteristic \(p\),
\[
 (jI+N)^p-(jI+N)=(j^p-j)I+N^p-N=-N.
\]
Here \(j^p=j\) and \(N^p=0\), since \(N^m=0\) and \(m\leq p\).  The kernel
of \(N\) on each block is the line generated by \(e_{j,0}\). \(\square\)

### Theorem 5.2 (saturated-source Smith bound)

Let \(K\subset E_{s,m}\) be any saturated sublattice of rank \(k\), and view
\(Q_p(D)|_K:K\to E_{s,m}\) as an integral matrix in lattice bases.  Under the
hypotheses of Theorem 5.1:

* the number of Smith invariants prime to \(p\) equals
  \(\operatorname{rank}_{\mathbb F_p}(N|_{K/pK})\);
* at least \(k-(s+1)\) Smith invariants are prime to \(p\);
* therefore at most \(s+1\) domain directions can have a Smith invariant
  divisible by \(p\) or lie in the rational kernel.

### Proof

By saturation, (2.2) identifies \(K/pK\) with a subspace of \(E/pE\).
Reduction of the restricted matrix is \(-N|_{K/pK}\).  The number of unit
Smith factors is exactly its rank over \(\mathbb F_p\).  Its nullity is
\[
 \dim\bigl((K/pK)\cap\ker N\bigr)\leq\dim\ker N=s+1.
\]
This proves all three assertions. \(\square\)

Taking \(K=K_T\) is legitimate because the actual contact lattice is
saturated.  The theorem is independent of the shape of the contact rows and
so applies, in particular, after imposing a Ferrers prefix of one-variable
raw jets.  In a rectangular terminal family,
\(\operatorname{rank}E=(s+1)m\); the exceptional proportion is at most
\(1/m\), tending to zero when the amplitude multiplicity grows.

This conclusion is deliberately precise.  It rules out a coefficientwise
or positive-density \(p\)-slope supplied by \(Q_p\) itself.  It does not bound
the valuation of the exceptional \(s+1\) Smith factors; a proposed rescue
must explicitly construct and height-control a projection onto those
semisimple directions.

### Theorem 5.3 (the actual contact lattice has no exceptional direction)

Assume in addition that \(K=K_T\), with \(T\ge s+1\).  Then
\[
 (K_T/pK_T)\cap\ker N=0,                              \tag{5.3}
\]
and every Smith invariant of
\(Q_p(D)|_{K_T}:K_T\to E_{s,m}\) is prime to \(p\).

**Proof.**  Let \(v\) belong to the intersection in (5.3).  Because
\(Nv=0\), it has the form
\[
                    v=\sum_{j=0}^{s}c_je_{j,0}.
\]
Every element of \(K_T/pK_T\) satisfies the reductions of the contact
rows.  In particular, for \(0\le n\le s<T\),
\[
                    0=A_nv=\sum_{j=0}^{s}c_jj^n.
\]
The coefficient matrix is the square Vandermonde matrix on
\(0,1,\ldots,s\).  Its determinant
\(\prod_{0\le i<j\le s}(j-i)\) is nonzero modulo \(p\), since \(p>s\).
Thus every \(c_j=0\).  Theorem 5.1 now says that the reduction of
\(Q_p(D)|_{K_T}\) is injective, so its mod-\(p\) column rank equals
\(\operatorname {rank}K_T\).  Equivalently all of its Smith invariants are
\(p\)-units. \(\square\)

Thus the \(s+1\)-dimensional allowance in Theorem 5.2 is sharp only for
general saturated sublattices.  It disappears completely for the contact
lattice relevant to the Hermite construction.  Projecting to the
semisimple quotient cannot reveal a hidden part of the same high-contact
source: it necessarily moves outside that source.

## 6. The perfect terminal vector is not exceptional

There is an especially direct check on the central perfect-contact vector.
Let
\[
             P(x)=\prod_{j=0}^{s}(x-j)^m
\]
and let \(f\) be the inverse formal Laplace transform of \(1/P(x)\).  It is
the unique exponential polynomial of this type, up to scale, with the
maximal initial zero.  The coefficient of \(e_{j,m-1}\) in \(f\) is the top
partial-fraction coefficient
\[
             c_{j,m}=\prod_{\ell\ne j}(j-\ell)^{-m}.          \tag{6.1}
\]
If \(p>s\), every denominator in (6.1) is a \(p\)-unit.  Thus over
\(\mathbb Z_{(p)}\), after primitive normalization, \(Nf\ne0\pmod p\).  For
also \(p\geq m\), Theorem 5.1 gives
\[
             Q_p(D)f\equiv-Nf\ne0\pmod p.                    \tag{6.2}
\]
So even the terminal Mahler vector does not acquire the hoped-for Fermat
divisibility once the amplitude multiplicity is nontrivial.

## 7. Ledger and consequence for the route

The exact ledger is now:

| attempted use of \(Q_p\) | surviving operator | cost / obstruction |
|---|---|---|
| homogenize at contact \(T\) | the single jet \(A_T\) | Fermat term erased |
| impose another \(p-1\) contacts | again a single boundary jet | no difference retained |
| retain the difference | \(u_{T+p-1}-u_T\) | window width at least \(p\) |
| band all retained differences | forest incidence matrix | Smith factors all \(1\) |
| act on an arbitrary saturated sublattice | \(-N\pmod p\) | all but at most \(s+1\) directions are \(p\)-units |
| act on the actual \(K_T\), \(T\ge s+1\) | injective modulo \(p\) | every Smith direction is a \(p\)-unit |

Therefore this computation closes the naive Fermat--Euler exit: it does not
give a growing subterminal kernel a uniform positive large-prime slope.  In
the two-parameter terminal regime it does not even give such a slope on a
positive-density set of coefficient directions.  Any viable refinement has
to add all three of the following, none of which is contained in
\(D^p-D\):

1. a block-dependent or matrix-valued arithmetic projection not represented
   by restriction of \(Q_p(D)\) to the actual contact lattice;
2. a mechanism rebuilding quadratic contact after that projection, since
   the high-contact lattice and the semisimple quotient intersect trivially;
3. enough unspent jet budget to retain a window of span \(p-1\).

The checker `tools/check-fermat-euler-jordan-window.py` verifies the integral
jet formula, the contact identities, the exact band Smith forms, the
Fermat--Jordan congruence, and Theorem 5.2 on a range of saturated contact
lattices.  Those computations are regression checks; the proofs above carry
the conclusion for all \(s,m,T,p\) in the stated ranges.
