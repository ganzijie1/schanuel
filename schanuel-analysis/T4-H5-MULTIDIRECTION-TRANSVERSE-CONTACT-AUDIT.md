# Multidirection transverse-contact audit on a fixed exponential graph

Date: 2026-11-28

## 0. Verdict

Different tangent directions remove the *algebraic diagonal* defect of using
the same one-parameter exponential in every block, and restriction to a line
can compress a multivariate coefficient box substantially.  This is a real
improvement in bookkeeping.

It does not produce a contact charge `o(M)`.

There are two distinct architectures.

1. If object `j` is restricted to its own direction and the resulting
   one-variable germs are put into a Wronskian, order `N_j` imposes `N_j`
   independent conditions in the `j`th coefficient space.  Their total
   incidence codimension is `sum N_j`, while the generic leading-pivot
   Wronskian contact is `sum N_j-binomial(L,2)`.  Hence the generic
   coefficient-incidence charge is already at least `M`.  These separate
   contacts need not add as a local intersection multiplicity: a two-object
   example below has two order-`N` directional contacts but local intersection
   number one.
2. If one object is required to have order `N` on `L` different tangent
   lines, the conditions define a union of curvilinear jets.  For `n=2` its
   exact length is

   \[
                 LN-\binom L2\qquad(L\le N).                 \tag{0.1}
   \]

   The support has fixed codimension two and no curve component, but its
   scheme length is exactly the desired macroscopic contact.  Intersection,
   Chow, and Fitting theories charge this length, not the codimension of its
   reduced support.

For fixed general `n`, the exact generic directional-jet rank is

\[
 C_n(L,N)=\sum_{d=0}^{N-1}
       \min\left\{L,{n+d-1\choose n-1}\right\}.             \tag{0.2}
\]

When the directions are below saturation this is `LN` minus a lower-order
overlap.  Above saturation, extra directions are redundant: the apparent
sum `LN` is not the order of any new independent contact condition.

Thus multidirection jets can reduce the *declared ambient Hilbert space* to
the correct transverse jet scheme, but that scheme still has length
`Theta(M)`.  They give a useful representation of the missing charge, not a
way to make it submacroscopic.

```text
REMOVES_COMMON_AMBIENT_FACTOR:                 YES
COMPRESSES_FULL_MULTIVARIATE_HILBERT_BOX:      YES
TRANSVERSE_JET_SCHEME_LENGTH:                  THETA(M)
EXTRA_DIRECTIONS_AFTER_SATURATION:              REDUNDANT
D_EFF_o_M:                                      NO
```

## 1. Fixed-`n` exponential graph and tangent directions

Let

\[
 \Phi_n(z)=
 (z_1,\ldots,z_n,e^{z_1},\ldots,e^{z_n})
 \in {\bf G}_a^n\times {\bf G}_m^n,                 \tag{1.1}
\]

with commuting invariant derivations

\[
                 \delta_i=\partial_{X_i}+Y_i\partial_{Y_i}.
                                                                  \tag{1.2}
\]

For a tangent vector `v=(v_1,...,v_n)`, put

\[
 \Phi_v(s)=\Phi_n(sv),\qquad
 \delta_v=\sum_i v_i\delta_i.                       \tag{1.3}
\]

For a polynomial with coordinatewise degrees

\[
 \deg_{X_i}F\le A_i,\qquad \deg_{Y_i}F\le B_i,
\]

the full coefficient-box dimension is

\[
                 Q=\prod_{i=1}^n(A_i+1)(B_i+1).      \tag{1.4}
\]

On a generic line, however,

\[
 X^aY^b\big|_{\Phi_v(s)}=v^a s^{|a|}e^{(b\cdot v)s}.
\]

If all `v_i` are nonzero and the numbers `b dot v` are distinct on the
`B`-box, the image is exactly

\[
 \operatorname {span}\{s^d e^{(b\cdot v)s}:
       0\le d\le A_\Sigma,\ 0\le b_i\le B_i\},
 \qquad A_\Sigma=\sum_iA_i,                           \tag{1.5}
\]

and therefore has dimension

\[
                 q_v=(A_\Sigma+1)\prod_i(B_i+1).      \tag{1.6}
\]

The initial Taylor matrix is a confluent Vandermonde matrix, so the first
`q_v` Taylor functionals have full rank.  Consequently, for `N<=q_v`,

\[
                 \operatorname {ord}_0F(\Phi_v(s))\ge N              \tag{1.7}
\]

is exactly `N` independent linear conditions on the line image.

For balanced `A_i=B_i=t`,

\[
 Q=t^{2n+o(1)},\qquad q_v=t^{n+1+o(1)}.              \tag{1.8}
\]

This is a genuine factor `t^{n-1}` compression for `n>=2`.  But the relevant
question is whether the remaining transverse conditions are smaller than the
contact they create.  They are not.

## 2. Separate objects on separate directions

Let `F_j` be restricted to direction `v_j` and write

\[
 f_j(s)=F_j(\Phi_{v_j}(s)),\qquad
 \operatorname {ord}_0f_j\ge N_j.                    \tag{2.1}
\]

The coefficient spaces of the `F_j` are separate.  Provided `N_j<=q_{v_j}`,
Section 1 shows that the incidence locus (2.1) has exact codimension

\[
                             C=\sum_{j=1}^L N_j.       \tag{2.2}
\]

If the germs are linearly independent, their Wronskian satisfies

\[
 M_W=\operatorname {ord}_0\operatorname {Wr}(f_1,\ldots,f_L)
       \ge \sum_jN_j-\binom L2.                       \tag{2.3}
\]

For generic distinct leading valuations equality holds.  Hence

\[
                         C=M_W+\binom L2\ge M_W.       \tag{2.4}
\]

Equation (2.4) concerns the generic stratum with those prescribed
valuations.  If leading jets cancel, the Wronskian order can be larger, but
that larger order is additional determinantal/Schubert incidence and does
not follow from the separate hypotheses (2.1).  If it is instead built in by
a sparse monomial such as `s^M`, its degree/valuation complexity is already
`M`.

Using different directions prevents a common factor in the ambient
multivariate polynomial ring, but it does not make the incidence codimension
sublinear in the scalar contact.

### Minimal failure of intersection aggregation

Directional contact attached to separate objects must not be confused with
their local intersection multiplicity.  In `k[[x,y]]`, take

\[
                         f=x^N+y,\qquad g=x-y^N.        \tag{2.5}
\]

Along the `x`-axis and `y`-axis respectively,

\[
                         f(s,0)=s^N,\qquad g(0,s)=-s^N.\tag{2.6}
\]

Thus the nominal directional contact sum is `2N`.  But

\[
 \det {\partial(f,g)\over\partial(x,y)}(0,0)
       =\det\begin{pmatrix}0&1\\1&0\end{pmatrix}=-1.  \tag{2.7}
\]

The formal inverse-function theorem gives `(f,g)=(x,y)` after a local change
of parameters, so

\[
                         i_0(f,g)=\dim_k k[[x,y]]/(f,g)=1.                 \tag{2.8}
\]

There is no theorem that can turn the two directional orders into an
intersection multiplicity of size `2N`: the transverse linear terms erase
it.  In this minimal example the two restricted germs are proportional, so
their Wronskian is zero.  Changing units can make a scalar Wronskian nonzero,
but then its contact belongs to the common scalar parameter and is paid by
the coefficient-incidence codimension (2.2), not by `i_0(f,g)`.

This gives the first half of a strict dichotomy:

* keep transverse linear terms, and the intersection charge can be `O(1)`
  but does not aggregate the directional contacts;
* remove enough transverse terms to make the contacts one common local jet
  scheme, and the scheme length grows as in Section 3.

### An explicit coprime model

Already the `Y`-independent subring of the `n=2` exponential graph gives a
strict example.  In additive coordinates `(X_1,X_2)`, choose distinct numbers
`lambda_j` and distinct integers `N_j`, and set

\[
 F_j=X_1^{N_j}+X_2-\lambda_jX_1,\qquad
 v_j=(1,\lambda_j).                                   \tag{2.9}
\]

Then

\[
                         F_j(sv_j)=s^{N_j}.            \tag{2.10}
\]

Each `F_j` is linear in `X_2`, hence irreducible, and distinct `F_j` are
coprime.  Nevertheless

\[
 \operatorname {ord}_0\operatorname {Wr}
    (s^{N_1},\ldots,s^{N_L})
       =\sum_jN_j-\binom L2,                           \tag{2.11}
\]

because the leading determinant is the Vandermonde determinant in the
`N_j`.  Thus absence of an ambient common factor does not remove the full
contact charge.

After all restrictions use the same scalar parameter `s`, every positive
order germ is divisible by `s`; a common uniformizer necessarily reappears in
the one-variable local ring.  A scalar Wronskian cannot simultaneously have
large common-base contact and avoid this local phenomenon.

## 3. One object on many directions: exact minimal model

Now take the two-variable polynomial ring `k[x,y]` and distinct directions

\[
                         v_k=(1,\lambda_k),\quad 1\le k\le L.             \tag{3.1}
\]

Order `N` on direction `v_k` is the curvilinear length-`N` scheme

\[
 I_k=(y-\lambda_kx,x^N),\qquad
 k[x,y]/I_k\simeq k[s]/(s^N).                         \tag{3.2}
\]

The union is defined by `I=intersection I_k`.  Since every `rad(I_k)=(x,y)`,

\[
                         \sqrt I=(x,y).               \tag{3.3}
\]

Thus the union is zero-dimensional, has support codimension two, and has no
curve component or common divisor.

For a polynomial `F=sum c_ab x^a y^b`, restriction to line `k` gives

\[
 F(s,\lambda_ks)=
       \sum_{d\ge0}s^d\sum_{a+b=d}c_{ab}\lambda_k^b. \tag{3.4}
\]

At homogeneous degree `d`, the `L` directional conditions form an ordinary
Vandermonde evaluation matrix of rank `min(L,d+1)`.  Therefore

\[
 \operatorname {length}(k[x,y]/I)
   =\sum_{d=0}^{N-1}\min(L,d+1).                       \tag{3.5}
\]

If `L<=N`, this is exactly

\[
                 \frac{L(L-1)}2+L(N-L+1)
                 =LN-\binom L2.                       \tag{3.6}
\]

This is the same derivative-tax expression as the generic Wronskian contact.
The transverse support has constant codimension, but its scheme length is
macroscopic.  Arithmetic intersection, Chow cycles, and Fitting ideals retain
that length through multiplicity.

## 4. Fixed general dimension

For `n` variables, let `H_d` be the dimension of degree-`d` homogeneous
polynomials:

\[
                         H_d={n+d-1\choose n-1}.        \tag{4.1}
\]

Evaluation at `L` generic projective directions has rank `min(L,H_d)`.
Consequently the union of the `N`-jets on these lines has exact generic
length

\[
                         C_n(L,N)=\sum_{d=0}^{N-1}\min(L,H_d).            \tag{4.2}
\]

Let `d_0` be the first degree with `H_d>=L`.  For fixed `n`,

\[
                         d_0=\Theta(L^{1/(n-1)}).       \tag{4.3}
\]

If `N>>d_0`, then

\[
 C_n(L,N)=LN-\Theta(L^{n/(n-1)}).                      \tag{4.4}
\]

Thus below saturation the transverse jet length has the same leading
exponent as the nominal total contact `LN`.

If `L>=H_{N-1}=Theta(N^{n-1})`, all homogeneous layers below `N` are
saturated and

\[
 C_n(L,N)=\sum_{d=0}^{N-1}H_d={n+N-1\choose n}
             =\Theta(N^n).                             \tag{4.5}
\]

This can be much smaller than `LN`, but it is not a free improvement.  It
means that vanishing on the chosen directions is already equivalent, through
order `N-1`, to vanishing of the complete multivariate jet.  Further
directions impose no new condition.  A determinant using more than
`C_n(L,N)` independent jet rows is identically zero; a product over all
directions repeats the same jet information and pays the number of factors in
its degree and height.

Hence the completed dichotomy is:

* separate transverse contacts may have intersection number one, in which
  case intersection theory does not aggregate them at all;
* a genuine union of independent directional jets has length `Theta(LN)` and
  pays the contact;
* a nominal sum larger than that length is redundant and cannot support a
  nonzero exterior determinant of the nominal size.

## 5. The natural `t`-window

Take fixed `n>=2`, balanced coordinate degrees

\[
                         A_i=B_i=t,\qquad L=t,\qquad N=t^{n+1}.          \tag{5.1}
\]

Then a generic line image has dimension

\[
 q_v=(nt+1)(t+1)^n=t^{n+1+o(1)},                      \tag{5.2}
\]

so order `N` is at the natural line capacity.  The ledgers are

\[
 \begin{array}{c|c}
 \text{quantity}&\text{exponent}\\ \hline
 \text{full coefficient box per object}&t^{2n}\\
 \text{full boxes for }L\text{ objects}&t^{2n+1}\\
 \text{line-image spaces for }L\text{ objects}&t^{n+2}\\
 \text{total contact }LN&t^{n+2}\\
 \text{generic multidirection jet length}&t^{n+2}(1-o(1)).
 \end{array}                                           \tag{5.3}
\]

For `n=2`, this reads

\[
 t^5\quad\longrightarrow\quad
 t^4,\qquad
 C_2(t,t^3)=t^4-\frac{t(t-1)}2.                       \tag{5.4}
\]

The multidirection construction successfully removes one power of `t` from
the declared ambient Hilbert budget.  The remaining `t^4` is exactly the
desired contact, not `o(t^4)`.

For every fixed `n>=2`, (4.4) gives

\[
 C_n(t,t^{n+1})
     =t^{n+2}-\Theta(t^{n/(n-1)})
     =t^{n+2}(1-o(1)).                                 \tag{5.5}
\]

## 6. Algebraic-group closure of different directions

If separate blocks use vectors `v_j` whose coordinates are sufficiently
independent over `Q`, the product trajectory

\[
 s\longmapsto(\Phi_n(sv_1),\ldots,\Phi_n(sv_L))        \tag{6.1}
\]

is no longer contained in the old equal-coordinate diagonal.  Its additive
coordinates still span one algebraic `G_a`, while the toric closure has rank
equal to the `Q`-rank of all exponential weights `v_{j,i}`.  This repairs the
specific zero-density defect of the common-direction product embedding.

It does not repair the incidence ledger.  A multiplicity estimate on the
larger closure sees either the sum of the directional jet lengths or the
multidegrees of all blocks.  The former is already `Theta(M)` by Sections
2--5; the latter is larger.  Algebraic independence of the directions removes
an exceptional subgroup but does not turn scheme length into reduced-support
codimension.

## 7. Consequence

Multidirection transverse contact is worth retaining as a compression tool:
it can replace an ambient `t^{2n+1}` coefficient budget by the correct
`t^{n+2}` curvilinear-jet budget and avoids an ambient common polynomial
factor.  But the exact Hilbert function of the union of jets shows that this
new budget equals the contact to leading order.

To go below `M`, a future method would have to attach an arithmetic invariant
to the *provenance* of separate objects that is smaller than the length of
their union jet scheme.  Ordinary intersection multiplicity, Chow length,
Fitting length, Grassmann/Schubert codimension, and Wronskian valuation all
record that length and therefore cannot supply the needed saving.

## 8. Reproduction

Run

```powershell
python computations/check_t4_h5_multidirection_transverse_contact.py
```

The checker verifies exact directional-evaluation ranks, the curvilinear
union-length formula, confluent exponential line dimensions, the explicit
coprime Wronskian, and the fixed-`n` exponent ledger.
