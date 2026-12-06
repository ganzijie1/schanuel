# The delta filtration has an exact Hermite dilation with boundary residue

Status: the diagonal weight `delta=d-q` gives an exact filtration of the
full coefficient map.  Its dilation is intertwined with an upper-
triangular Hermite dilation on source columns.  For the finite honest type
set the only defect is an explicit tail of virtual Hermite types beyond
`a+r+2v<=D`; that tail begins strictly at deficit `d>D`.  Thus the
low-deficit coefficient map has a genuine intertwiner, while the full old
image has a boundary-residue obstruction.  Preserving the old-plus-triangle
space is equivalent to absorbing this explicit residue.  This is a precise
projected-closure target (`PCL`), weaker than the full `ITL` of Note 1107.

## 1. Exact support in the diagonal weight

The honest endpoint generator is

\[
 g_{a,r,v}=t^rw^{a+r}(2+tw)^r(1+tw)^{-a}
              (e^{tw^2}-1)^v,                                  \tag{1}
\]

with `0<=r<=a` and `a+r+2v<=D`.  A source column is
`c=(u,a,r,v)`.  Put

\[
 P_{(q,d),c}=[t^{q-u}w^d]g_{a,r,v}.                            \tag{2}
\]

Choose `alpha` powers of `tw` from `(2+tw)^r`, `beta` powers from
`(1+tw)^(-a)`, and exponential degree `ell>=v`.  A contributing term has

\[
 d=a+r+\alpha+\beta+2\ell,
 \qquad
 q-u=r+\alpha+\beta+\ell.                                     \tag{3}
\]

Subtracting gives the exact identity

\[
 \boxed{\delta:=d-q=a+\ell-u.}                                \tag{4}
\]

Consequently every nonzero entry in column `c` satisfies

\[
 \boxed{\delta\ge\omega(c),
 \qquad \omega(u,a,r,v)=a+v-u.}                               \tag{5}
\]

The leading diagonal `delta=omega(c)` is exactly the lowest exponential
degree `ell=v`; `r,alpha,beta` do not change it.

Let

\[
 F_pM=\operatorname {span}\{e_c^*: \omega(c)\le p\}            \tag{6}
\]

in the actual source-row space.  Equation (5) proves, without any
intertwiner assumption,

\[
 \boxed{P_{(q,d),*}\in F_{d-q}M.}                              \tag{7}
\]

Thus the old row image is a filtered subspace for the induced filtration
`O cap F_pM`.  Gaussian elimination and the Schur quotient can always be
performed with bases adapted to this filtration.  This proves filtered
linearity of the old-row Schur operation; it does not yet prove invariance
under the `x` successor inside one fixed `delta` grade.

## 2. Exact Hermite dilation on the enlarged source

Let `lambda` be an invertible scalar and let `D_lambda` multiply output
row `(q,d)` by `lambda^(d-q)`.  Put

\[
 F(y)=e^y-1,
\]

and define the upper-triangular coefficients

\[
 C_{jv}(\lambda)
 =[z^j]\left((1+z)^\lambda-1\right)^v,
 \qquad j\ge v.                                                  \tag{8}
\]

They satisfy

\[
 F(\lambda y)^v=\sum_{j\ge v}C_{jv}(\lambda)F(y)^j.             \tag{9}
\]

The variable substitution `(t,w)->(t/lambda,lambda w)` leaves `tw`
fixed and sends `tw^2` to `lambda tw^2`.  Hence

\[
 g_{a,r,v}(t/\lambda,\lambda w)
 =\lambda^a\sum_{j\ge v}C_{jv}(\lambda)g_{a,r,j}(t,w).          \tag{10}
\]

Taking coefficients and including the source shift gives

\[
 \boxed{
 \lambda^{d-q}P_{(q,d),(u,a,r,v)}
 =\lambda^{a-u}\sum_{j\ge v}C_{jv}(\lambda)
 P_{(q,d),(u,a,r,j)}.}                                         \tag{11}
\]

If all virtual Hermite columns `j>=v` are admitted, (11) is an exact
intertwiner

\[
 \boxed{D_\lambda P=P\mathcal C_\lambda,}                      \tag{12}
\]

where `C_lambda` is block upper triangular in `v`, with fixed `(u,a,r)`.
Its diagonal entry is

\[
 \lambda^{a-u}C_{vv}(\lambda)
 =\lambda^{a+v-u}=\lambda^{\omega(c)}.                          \tag{13}
\]

Thus the proposed diagonal column weights are the diagonal of a genuine
upper-triangular source action.  The off-diagonal terms are forced Hermite
mixing, not an error in the weight.

## 3. The finite honest chart and its exact residue

For fixed `(a,r)`, the honest source stops at

\[
 v_{max}(a,r)=\left\lfloor{D-a-r\over2}\right\rfloor.          \tag{14}
\]

Split (11) at this bound.  On the honest coefficient matrix,

\[
 \boxed{D_\lambda P=P\mathcal C_\lambda^{hon}+R_\lambda,}      \tag{15}
\]

where

\[
 (R_\lambda)_{(q,d),(u,a,r,v)}
 =\lambda^{a-u}
 \sum_{j>v_{max}(a,r)}C_{jv}(\lambda)
 P^{vir}_{(q,d),(u,a,r,j)}.                                    \tag{16}
\]

Every virtual summand in (16) has minimum deficit

\[
 d_{min}=a+r+2j>D.                                              \tag{17}
\]

Therefore

\[
 \boxed{R_\lambda|_{d\le D}=0.}                               \tag{18}
\]

This proves an exact dilation intertwiner for the entire low-deficit
packet.  It also identifies why it fails on the complete old rectangle:
the intermediate rows `d>D` see precisely the virtual-Hermite residue
(16).  In a window `d<=d_max`, its column space is contained in the span
of the virtual columns, giving the explicit bound

\[
 \operatorname {rank}R_\lambda\le
 B\sum_{a=0}^D\sum_{r=0}^{\min(a,D-a)}
 \left[
 \left\lfloor{d_{max}-a-r\over2}\right\rfloor
 -\left\lfloor{D-a-r\over2}\right\rfloor
 \right]_+.                                                       \tag{18a}
\]

Thus the commutator is boundary-supported and finite-rank in every
interface window.  The bound grows with the intermediate band; no
page-independent rank bound is presently claimed.

## 4. Infinitesimal commutator

Put `lambda=e^tau` and differentiate at `tau=0`.  Since

\[
 {d\over d\tau}_{|0}
 \left((1+z)^{e^\tau}-1\right)^v
 =v z^{v-1}(1+z)\log(1+z),                                    \tag{19}
\]

the infinitesimal Hermite mixing matrix is

\[
 L_{jv}=
 \begin{cases}
 v,&j=v,\\
 \displaystyle
 {v(-1)^{j-v+1}\over(j-v+1)(j-v)},&j>v.
 \end{cases}                                                    \tag{20}
\]

Let `Delta` be diagonal on output rows with entry `d-q`.  Let `W+N` be
the honest source operator whose diagonal is `omega(c)` and whose strict
upper `v` part is (20), together with the scalar `a-u`.  Differentiating
(15) gives the exact commutator formula

\[
 \boxed{\Delta P-P(W+N)=R',}                                  \tag{21}
\]

where `R'` is the derivative of (16) and is zero on `d<=D`.

If one uses only the diagonal operator `W`, then

\[
 \Delta P-PW=PN+R'.                                            \tag{22}
\]

Thus a purely diagonal intertwiner does **not** exist in general; the
strictly upper Hermite term `N` is unavoidable.  Formula (22) is the
requested explicit commutator decomposition.

## 5. The exact projected-closure condition

Let `O` be the actual old-row image and `Theta_n` the triangular packet,
and put

\[
 A=O+\Theta_n.                                                  \tag{23}
\]

For every old row `p_(q,d)`, equation (15) can be read on row vectors as

\[
 p_{q,d}\mathcal C_\lambda^{hon}
 =\lambda^{d-q}p_{q,d}-(R_\lambda)_{q,d}.                      \tag{24}
\]

Since the first term on the right already lies in `O`, the honest Hermite
dilation preserves the old image if and only if its boundary residues are
absorbed.  Preservation of `A` additionally requires preservation of the
adjoined triangle.  Thus the exact two conditions are

\[
 \boxed{
 R_\lambda(\text{old rows})\subset A,
 \qquad
 \Theta_n\mathcal C_\lambda^{hon}\subset A.}                   \tag{25}
\]

It is enough to test (25) infinitesimally with `R'` together with the
finite upper-triangular powers needed in the chosen jet window.

This gives a weaker and correctly coordinated target than full `ITL`:

> **Projected closure lemma `PCL(s,n)`.**  In the finite window used by
> the joint cofactor, the virtual-Hermite residues (16) of all old rows
> belong to `O+Theta_n`, the latter space is stable under the honest
> Hermite dilation, and after passing to the half Schur quotient the
> residue images vanish on every selected `delta` grade.

Under `PCL`, the upper-triangular source dilation descends to the relative
quotient.  The old-row Schur operation is then `delta`-filtered by (7),
and its associated graded is governed by the diagonal weights (13).  This
is precisely the amount of closure needed to keep Newton/`x` corrections
from crossing diagonal grades.  It does not assert separate induced
operators `T,X,Y` on the entire source-coordinate space.

## 6. What remains

Equations (4), (11), (15), and (21) are uniform identities.  The remaining
question is the finite relative membership (25).  It can be checked from
the actual old coefficient matrix by adjoining the explicit virtual
columns in (16), and from the actual triangle matrix, by testing

\[
 \operatorname {rank}[A\ R_\lambda\ 
      \Theta_n\mathcal C_\lambda^{hon}]
 =\operatorname {rank}A.                                      \tag{26}
\]

Unlike the tests incorrectly proposed before the coordinate correction in
Note 1107, (26) needs no assumed action of label shifts on source rows: the
residue vectors are computed directly by the coefficient formula (1).

On `d<=D`, (18) proves (26) automatically.  Only the intermediate old
deficits `D<d<d_0` must be tested or proved.  This localizes the remaining
closure problem exactly to the already-known finite Ferrers correction
band of Note 1071.

## 7. Verification

Run

```text
python tools/check-delta-hermite-dilation.py --maximum-s 4 --lambda-value 3/2
```

The checker verifies the support identity (4), the exact dilation (11) in
finite coefficient windows, the vanishing (18), and the infinitesimal
coefficients (20).
