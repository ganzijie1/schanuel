# The universal bordered incidence complex and its Tor criterion

## Status

`THEOREM` over a universal integral coordinate ring: the framed-period
incidence is represented by an explicit two-term perfect complex. After
inverting the theta determinant, its residual equation is the Schur
obstruction `mu-beta*T^(-1)*alpha`; its determinant line is
`det(T)*mu-beta*adj(T)*alpha`, and in a defect-one chart it is `p*mu-a*b`.
`THEOREM`: the construction and obstruction are invariant under all allowed
basis and lift changes. `CRITERION`: excess derived incidence is equivalent
to `mu`-torsion in `coker(T)`. `BARRIER`: the universal formal-coordinate
ring is normally Tor-independent and supplies no adelic realization.

## 1. The universal integral ring

Let `R` be a complete noetherian domain and set

\[
 A=R[[F_1,\ldots,F_m]].                                        \tag{1.1}
\]

Let `I_F=(F_1,...,F_m)`. Choose a rank-one residual coordinate
`mu in I_F`. It may be a primitive integral linear form in the `F_i`. If the
desired coordinate is

\[
 \mu=c\mathbin{\cdot}\log(1+F),                                \tag{1.2}
\]

replace `A` by its integral divided-power envelope and use
`log_PD(1+F)`. Nothing below requires an ordinary logarithm with
denominators to lie in (1.1).  The divided-power replacement is not being
asserted to remain a noetherian domain; the matrix identities below hold
over any commutative ring, while every nonzerodivisor or finiteness
hypothesis used in the Tor and Fitting statements is stated separately.

Let `E,G` be free `A`-modules of rank `r`, and let

\[
 T:E\longrightarrow G,
 \qquad \alpha:{\cal L}_0\longrightarrow G,
 \qquad \beta:E\longrightarrow{\cal L}_2                    \tag{1.3}
\]

with `L_0,L_2` free of rank one. In the intended application `T` is the
primitive theta matrix and `alpha=j(F)` is a chosen integral interpolation
of the universal framed-period coordinates. These are honest module maps;
no motivic interpretation is asserted.

## 2. The well-typed incidence complex

For a rank-one map `s:L_0 -> L_2`, define

\[
 B_s=
 \begin{pmatrix}T&\alpha\\ \beta&s\end{pmatrix}:
 E\oplus{\cal L}_0\longrightarrow G\oplus{\cal L}_2           \tag{2.1}
\]

and the two-term perfect complex

\[
 {\cal C}_s=[E\oplus{\cal L}_0
 \mathbin{\mathop{\longrightarrow}^{B_s}}
 G\oplus{\cal L}_2].                                          \tag{2.2}
\]

The affine incidence equations `Tu=alpha` and `beta u=0` are the chart
`t=1` of the homogeneous equations

\[
 Tu-t\alpha=0,\qquad \beta u=0,                                \tag{2.3}
\]

which are represented by (2.1) with `s=0` and `alpha` replaced by `-alpha`.
The version `s=mu` compares the incidence obstruction with the residual
divisor `mu=0`.

Put `d=det(T)` and suppose `d` is a nonzerodivisor. Over `A[1/d]`, block
Gaussian elimination gives the exact identity

\[
 \begin{pmatrix}1&0\\-\beta T^{-1}&1\end{pmatrix}
 B_s
 \begin{pmatrix}1&-T^{-1}\alpha\\0&1\end{pmatrix}
 =\begin{pmatrix}T&0\\0&s-\beta T^{-1}\alpha\end{pmatrix}.    \tag{2.4}
\]

Thus for `s=0` the localized obstruction to (2.3) is precisely

\[
 \tau=\beta T^{-1}\alpha,                                     \tag{2.5}
\]

and for `s=mu` it is `mu-tau`. This constructs the localized linking scalar
of Notes 501--504 inside `Perf(A)` without calling it a motivic Toda bracket.

## 3. Determinant and Fitting line

The block determinant formula, cleared of denominators, is

\[
 \Delta_s=\det(B_s)
 =d\,s-\beta\operatorname {adj}(T)\alpha.                      \tag{3.1}
\]

It is the canonical section of

\[
 \det(G\oplus{\cal L}_2)
 \otimes\det(E\oplus{\cal L}_0)^{-1}.                          \tag{3.2}
\]

If `Delta_s` is a nonzerodivisor, (2.2) has no degree `-1` homology and

\[
 \operatorname {Fitt}_0 H^0({\cal C}_s)=(\Delta_s).            \tag{3.3}
\]

More generally (3.1) remains its determinant-line section even when lower
homology is present.

Assume locally that the theta map has one nonunit elementary direction. If
unimodular changes reduce it to

\[
 T\simeq\operatorname {diag}(I_{r-1},p),                        \tag{3.4}
\]

then integral elimination of the unit block reduces (2.1) to a unit block
plus

\[
 B_{\rm def}=
 \begin{pmatrix}p&a\\b&\mu'\end{pmatrix},
 \qquad
 \operatorname {Fitt}_0 H^0({\cal C}_\mu)
 =(p\mu'-ab).                                                   \tag{3.5}
\]

Here `a,b` are the projections of `alpha,beta` to the defect quotient and
`mu'` includes the integral contribution eliminated through the unit block.
The favourable transmission block of Note 504 is `a=1,b=0`, for which
`B_def` is unimodularly equivalent to `diag(1,p*mu')`.

Formula (3.5) also gives the exact cancellation test:

1. if `ab=0`, the surviving line is `p*mu'`;
2. if `ab in (p*mu')` and `1-ab/(p*mu')` is a unit, the same divisor survives
   up to a unit; and
3. if `ab` has smaller order, or has the same initial form as `p*mu'`, it
   respectively dominates or can cancel the desired product.

## 4. Basis and lift invariance

Let

\[
 T'=UTV,
 \quad\alpha'=U\alpha v,
 \quad\beta'=u\beta V,
 \quad s'=usv,                                                  \tag{4.1}
\]

where `U,V` are invertible and `u,v` are units on the two rank-one lines.
Then

\[
 B'_{s'}=\operatorname {diag}(U,u)B_s\operatorname {diag}(V,v),\tag{4.2}
\]

so its perfect-complex isomorphism class is unchanged,

\[
 s'-\beta'(T')^{-1}\alpha'
 =u(s-\beta T^{-1}\alpha)v,                                   \tag{4.3}
\]

and `Delta_s` changes only by the determinant-line unit
`det(U)u det(V)v`.

Changing the lift `alpha` by `Ta` is the right block operation

\[
 \alpha\mapsto\alpha+Ta,qquad s\mapsto s+\beta a,             \tag{4.4}
\]

while changing `beta` by `bT` is the left block operation

\[
 \beta\mapsto\beta+bT,qquad s\mapsto s+b\alpha.              \tag{4.5}
\]

The simultaneous change has the expected additional `bTa` term. Equations
(4.4)--(4.5) leave the Schur complement and determinant section unchanged.
Thus the invariant is not a chosen numerator `beta adj(T) alpha` by itself,
but the bordered perfect complex and its determinant line.

## 5. The exact Tor criterion

Let `M=coker(T)`, and assume

\[
 0\longrightarrow E\mathbin{\mathop{\longrightarrow}^{T}}G
 \longrightarrow M\longrightarrow0                            \tag{5.1}
\]

is exact.  Assume in addition that `mu` is a nonzerodivisor on `A`, so that
`[A --mu--> A]` is a free resolution of `A/(mu)`.  Tensoring (5.1) with
`A/(mu)` then gives

\[
 \operatorname {Tor}_1^A(M,A/(\mu))
 \simeq\ker(\mu:M\longrightarrow M)
 \simeq\ker(T\bmod\mu).                                      \tag{5.2}
\]

Equivalently,

\[
 \operatorname {Tor}_1^A(M,A/(\mu))
 \simeq (TE:_G\mu)/TE,                                       \tag{5.3}
\]

where `(TE :_G mu)={g in G:mu*g in TE}`. Therefore the following
are equivalent:

1. the theta module and residual divisor are Tor-independent;
2. multiplication by `mu` is injective on `M`;
3. `T mod mu` has no new kernel; and
4. `(TE :_G mu)=TE`.

At a defect-one chart `M=A/(p)`, assume also that `p` is a nonzerodivisor
on `A`, so that `0 -> A --p--> A -> A/(p) -> 0` is a free resolution.  Then
(5.2) becomes

\[
 \operatorname {Tor}_1^A(A/(p),A/(\mu))
 \simeq ((p):\mu)/(p).                                        \tag{5.4}
\]

If `mu mod p` is a nonzerodivisor in `A/(p)`,
then (5.4) is zero. In particular, over the universal ring `R[[F_i]]`, a
primitive formal coordinate `mu` normally remains nonzero modulo a prime
of `R`; adjoining independent period variables does not create excess Tor.

Under these two nonzerodivisor hypotheses, the same statement is

\[
 \operatorname {Tor}_1^A(A/(p),A/(\mu))
 \simeq ((p)\cap(\mu))/(p\mu).                                 \tag{5.5}
\]

Hence the minimal non-Tor criterion is

\[
 (p)\cap(\mu)\ne(p\mu),                                      \tag{5.6}
\]

or, in higher rank, any of the equivalent failures in (5.2)--(5.3).

## 6. What Tor independence does and does not rule out

If (5.2) vanishes, the derived pullback of the theta module to `mu=0` is its
ordinary pullback. There is no negative homology and no excess-intersection
class capable of adding a new Fitting length. The product `p*mu` may still
appear in (3.5), and the unit off-diagonal block of Note 504 can put that
product on one cyclic line. But this is an explicitly supplied module
extension, not a gain manufactured by derived intersection. If that
extension is forgotten or split before saturation, the theta and residual
divisors again contribute independently.

If (5.2) is nonzero, derived pullback has a genuine degree `-1` class. That
is necessary for an **excess-incidence** mechanism, but not sufficient for
the desired transmission: the classes of `alpha` and `beta` must meet that
same torsion direction, and the initial form of `ab` must pass the
cancellation test after (3.5). A minimal useful condition is therefore

\[
 0\ne[\alpha]\in\ker(\mu:M\longrightarrow M),
 \qquad
 \langle[\beta],[\alpha]\rangle_T
 =\beta T^{-1}\alpha\bmod A\ne0,                              \tag{6.1}
\]

where `[beta]` is its class modulo the row image of `T`, after projection to
the selected defect line. This must be combined with
`in(ab) != in(p*mu')` when the two orders coincide. This is the algebraic
content hidden by the phrase "non-Tor-independent incidence."

## 7. What remains arithmetic

The complex (2.2) is a strict universal construction in `Perf(A)`. It proves
that the period-torsor incidence target of Notes 502--504 is algebraically
coherent and gives prime-by-prime tests through (3.5), (5.2), and (6.1).
It does not construct:

1. an integral framed-period coordinate ring common to the selected complex
   comparison point and all finite places;
2. a canonical map `j(F)` into the primitive theta quotient;
3. compatible specializations of `mu` realizing `c dot log(1+F)`;
4. a lattice-independent adelic metric or product formula for (3.2); or
5. the fixed positive-dimensional residual ideal required by Note 503.

Thus the universal bordered complex is the correct well-typed algebraic
model, not the missing adelic realization theorem. Moreover, its generic
formal-coordinate version is Tor-independent; any claimed arithmetic gain
must exhibit the specific Tor class and defect pairing in (6.1), or exhibit
the explicit nonsplit extension block of Note 504, rather than infer gain
from the formal variables alone.

## 8. Forward correction: Ext, not Tor, is the minimal transmitter

Note 508 computes

\[
 \operatorname {Ext}^1_A(A/(p),A/(\mu))=A/(p,\mu).
\]

Its primitive class is represented by the triangular block
`[[p,1],[0,mu]]` and the cyclic middle module `A/(p*mu)`.  This class exists
when `p,mu` are a regular sequence and (5.5) is zero.  Therefore the Tor
criterion in Sections 5--6 is exact for **excess derived intersection**, but
nonzero Tor is not necessary for ordinary same-line transmission.  The
minimal target is a primitive Yoneda extension; excess Tor is only one
possible way to produce a more general bordered correction.
