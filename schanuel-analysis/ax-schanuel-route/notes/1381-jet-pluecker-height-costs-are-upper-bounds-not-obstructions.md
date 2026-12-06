# Jet Pluecker height costs are upper bounds, not obstructions

## 1. A presentation-level complexity budget

Continue with the chosen affine presentation of Notes 1379--1380.  Work
first over an integral polynomial model.  Suppose that

* every local equation `f_i` has coordinate degree at most `delta` and
  coefficient `l1`-norm at most `F>=1` at every chosen archimedean
  embedding;
* each derivation has the form
  `D_j=sum_l P_jl partial_l`, where `deg P_jl<=s` and
  `sum_l ||P_jl||_1<=C`;
* `s>=1`.  Denominators, if present, must be cleared separately and their
  degree and height added to the budget below.

For `|beta|<=D` and `|alpha|=t<T`, repeated use of

\[
 \deg(D_jP)\leq\deg P+s-1,
 \qquad \|D_jP\|_1\leq C\deg(P)\|P\|_1                 \tag{1.1}
\]

gives

\[
 \deg(D^\alpha f^\beta)
 \leq \Delta_{D,T}:=D\delta +(T-1)(s-1),               \tag{1.2}
\]

and the convenient uniform bound

\[
 \|D^\alpha f^\beta\|_1
 \leq B_{D,T}:=F^D C^{T-1}\Delta_{D,T}^{T-1}.          \tag{1.3}
\]

Restriction to `V` does not increase the degree in the chosen quotient
filtration.  Equations (1.2)--(1.3) are presentation-dependent bounds, not
intrinsic invariants of `V`.

For the standard logarithmic derivations on the additive--multiplicative
ambient group, polynomial coordinates (or Laurent exponent width in the
torus variables) have `s=1`: ordinary derivatives lower degree and
multiplication by a torus coordinate restores at most that degree.  Thus in
this important case

\[
                         \Delta_{D,T}=D\delta.           \tag{1.4}
\]

For rational local equations, both forming monomials and differentiating
increase denominator powers.  After a common denominator is chosen, its
`O(D+T)` degree and height cost must be included; (1.4) cannot be quoted
without this qualification.

## 2. Maximal minors

Let `r` be the generic rank of the jet matrix, and use an `r by (r+1)`
circuit as in Note 1380.  Every affine Pluecker coefficient is an `r by r`
minor.  The determinant expansion gives the rigorous bounds

\[
 \deg_q a_j\leq r\Delta_{D,T},
 \qquad
 \|a_j\|_1\leq r!B_{D,T}^{r}.                         \tag{2.1}
\]

Consequently its naive logarithmic coefficient height satisfies

\[
 h_{\rm coeff}(a_j)
 \leq r\{D\log F+(T-1)(\log C+\log\Delta_{D,T})\}
       +\log(r!).                                       \tag{2.2}
\]

Over a number field this statement is applied at all embeddings after an
integral denominator clearing; the finite-place denominator contribution
must be added.  Primitive/projective normalization can only lower this
particular affine upper bound.

If an algebraic point `q` is later substituted, the standard evaluation
estimate has the additional form

\[
 h(a_j(q))\leq \deg_q(a_j)h(q)+h_{\rm coeff}(a_j)
                 +O(\deg_q(a_j)),                       \tag{2.3}
\]

with a constant depending on the chosen coordinates and number field.  No
arithmetic height is available from (2.3) when the selected `p` is a generic
transcendental complex point.

## 3. Comparison with the superlinear vanishing order

At the largest dimension-count order of Note 1379,

\[
 T\asymp D^{1+1/n},\qquad
 r\leq R_T=O(T^n)=O(D^{n+1}).                           \tag{3.1}
\]

For polynomial logarithmic derivations (`s=1`) and a fixed presentation,
(2.1)--(2.2) give

\[
 \deg_q a_j=O(D^{n+2}),
 \qquad
 h_{\rm coeff}(a_j)
   =O(D^{n+2+1/n}\log D).                               \tag{3.2}
\]

Both upper bounds grow much faster than
`T=Theta(D^(1+1/n))`.  If `s>1`, then `Delta=O(D+T)=O(T)` and the degree
upper bound is larger still.  These estimates identify the worst-case
budget that an arithmetic determinant or slope argument must accommodate.

They do **not** prove that the budget is necessary, and therefore do not
prove an obstruction to the jet construction.

## 4. Why no lower bound follows

Hadamard and determinant-expansion estimates are one-sided.  Three effects
prevent reversing them:

1. determinants can have extensive cancellation;
2. all affine minors can acquire a large common factor which disappears in
   the primitive projective Pluecker point;
3. a variable row change multiplies every affine Pluecker representative by
   its determinant without changing the kernel map to the Grassmannian.

There is no positive degree or height lower bound depending only on `D,T`
and the entry upper bounds.  For example,

\[
 \begin{pmatrix}1&q^L&0\\0&1&0\end{pmatrix}            \tag{4.1}
\]

has arbitrarily high-degree entries but the constant kernel line generated
by `(0,0,1)` and primitive maximal-minor vector `(0,0,1)`.  Conversely,
multiplying `(1,q)` by `q^L` raises the degrees of its affine Pluecker
representative by `L` while leaving the projective kernel `[-q:1]`
unchanged.

Thus (3.2) cannot be compared with the vanishing order by simply declaring
"height exceeds multiplicity."  A genuine negative result would require a
lower bound for the primitive projective height or for a nonzero evaluated
minor.  A positive result would need a specially chosen minor, cancellation,
or slope estimate substantially sharper than (2.2).

## 5. Precise conclusion

The chosen jet matrix admits explicit polynomial upper bounds for the
`q`-degree and naive coefficient height of its Pluecker auxiliaries.  In the
critical range those generic upper bounds dominate the available order of
vanishing.  Nothing presently proves a matching lower bound, and affine
Pluecker heights are not invariant under row presentation.  Therefore the
calculation is a height **budget**, not an obstruction theorem.

Run

```text
python tools/check-jet-pluecker-height-budget.py
```

The checker evaluates the exact combinatorial budget and verifies the two
no-lower-bound examples symbolically.
