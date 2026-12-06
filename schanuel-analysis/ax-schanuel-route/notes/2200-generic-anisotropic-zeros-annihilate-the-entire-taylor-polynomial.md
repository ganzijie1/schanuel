# Note 2200. Generic anisotropic zeros annihilate the entire Taylor polynomial

## 1. Complete weight separation

Retain Note 2197's complex Cayley tails and anisotropic cutoffs.  For the
finite derivative support

\[
 \mathcal S(P,L)=\{\alpha\ne0:(\partial^\alpha P)(L)\ne0\},
\]

choose \(\lambda\) outside every hyperplane

\[
 W_\lambda(\alpha)=W_\lambda(\beta),
 \qquad\alpha\ne\beta\in\mathcal S(P,L).             \tag{1.1}
\]

Then all weights, not merely the minimum, are distinct.  Such positive
rational \(\lambda\) exist because only finitely many proper hyperplanes
are excluded.

## 2. Successive dominance

Order the support as

\[
 W_\lambda(\alpha_1)<\cdots<W_\lambda(\alpha_R).     \tag{2.1}
\]

Taylor's formula is finite:

\[
 P(L-T(N))
 =\sum_{j=1}^R c_{\alpha_j}
   \prod_iT_{i,N_i(N)}^{\alpha_{j,i}},                \tag{2.2}
\]

where every \(c_{\alpha_j}\ne0\) by definition of the support.  If the
left side vanished for infinitely many \(N\), division by the first term
and Note 2197's modulus asymptotics would give

\[
 0=c_{\alpha_1}(1+o(1)),                              \tag{2.3}
\]

a contradiction.  Equivalently, if coefficients not known in advance
are allowed, the same argument first forces \(c_{\alpha_1}=0\); deleting
that term and iterating forces every coefficient to vanish.

Thus:

\[
 \boxed{
 P(L-T(N))=0\text{ for infinitely many }N
 \Longrightarrow P=0,}                               \tag{2.4}
\]

provided \(P(L)=0\), all active tails are nonzero, and the anisotropic
weights separate the finite Taylor support.  The constant coefficient is
already zero, and (2.3) eliminates every positive derivative coefficient.

The statement remains valid for any finite tail polynomial whose terms
have distinct exponential modulus weights and nonzero asymptotic leading
constants.

## 3. Relation to the Ax--Schanuel exit

This sharpens Note 2184.

* If the arithmetic zero can be identified exactly with a fixed nonzero
  relation residual \(P(L-T(N))\), infinitely many zeros are impossible;
  no separate weak-special descent is needed.
* If the zero belongs to a larger determinant whose leading tail
  coefficient is only a derivative or Pluecker coordinate of the
  relation, successive dominance annihilates those exposed coefficients.
  The remaining kernel then defines the horizontal/exceptional locus to
  which Ax--Schanuel and minimal-arity descent apply.

Hence the geometric endgame is no longer the weak point.  The decisive
unproved bridge is to identify the forced arithmetic determinant zeros
with a finite tail polynomial having the separated support above.

## 4. Verification

Run

```text
python tools/check-note2200-total-weight-separation.py
```

The checker audits complete separation for a representative multivariate
derivative support.  The proof of (2.4) is the finite ordered exponential
dominance argument above.
