# Note 2067. Integral deck suspension preserves the defect and splits after an exponential shear

## 1. Result

Let

\[
 W=\{(A,B)\in\mathbf G_a^n\times\mathbf G_m^n:
       F(A)=0,\ B=\beta\},                            \tag{1.1}
\]

where `F` is the irreducible defect-one relation of a least-arity
algebraic-logarithm counterexample.  A natural attempt to turn the isolated
point `(a,beta)` into a positive-dimensional input for Ax--Schanuel is to
introduce `r` deck parameters.  For an integral matrix

\[
 K\in M_{n\times r}(\mathbf Z),                       \tag{1.2}
\]

put

\[
 X=A+KT,qquad
 Y_i=B_i\prod_{j=1}^r Z_j^{K_{ij}}.                  \tag{1.3}
\]

Then the suspended variety is

\[
 V_K=\left\{
 F(X-KT)=0,quad
 Y_i=\beta_i\prod_j Z_j^{K_{ij}} (1\le i\le n)
 \right\}\subset G_{n+r}.                            \tag{1.4}
\]

It contains the `r`-dimensional exponential germ

\[
 T\longmapsto
 (a+KT,T;\ \beta\exp(T)^K,\exp T).                  \tag{1.5}
\]

This does not promote the selected relation to new Ax data.  The exact
reason is the following splitting theorem.

> **Integral suspension theorem.**  The map
> \[
> \Phi_K(A,T;B,Z)=(A+KT,T;BZ^K,Z)                    \tag{1.6}
> \]
> is an algebraic group automorphism over `Q`, preserves the exponential
> graph exactly, and satisfies
> \[
> V_K=\Phi_K(W\times G_r),                            \tag{1.7}
> \]
> \[
> V_K\cap\Gamma_{\exp,n+r}
> =\Phi_K\bigl((W\cap\Gamma_{\exp,n})
>               \times\Gamma_{\exp,r}\bigr).        \tag{1.8}
> \]

Thus quotienting the visible `r`-dimensional weakly special direction
recovers the original isolated intersection exactly.

## 2. Proof

The inverse of (1.6) is

\[
 \Phi_K^{-1}(X,T;Y,Z)=(X-KT,T;YZ^{-K},Z),            \tag{2.1}
\]

so `Phi_K` is an algebraic group automorphism.  Integrality of `K` is
precisely what makes `Z^K` an algebraic torus character.

If `(B,Z)=(exp A,exp T)`, then

\[
 BZ^K=\exp(A)\exp(T)^K=\exp(A+KT).                  \tag{2.2}
\]

Hence `Phi_K(Gamma_exp)=Gamma_exp`.  Substitution in (1.1) gives (1.7),
and intersecting (1.7) with the invariant graph gives (1.8).

The dimensions make the conservation law explicit.  Since

\[
 \dim W=n-1,qquad \dim G_r=2r,
\]

we have

\[
 \dim V_K=n-1+2r.                                    \tag{2.3}
\]

Inside the ambient group of dimension `2(n+r)`, the expected dimension of
its intersection with the `(n+r)`-dimensional exponential graph is

\[
 (n-1+2r)+(n+r)-2(n+r)=r-1.                          \tag{2.4}
\]

The component (1.5) has dimension `r`, hence excess one.  This is exactly
the original defect one plus a split free factor; it is not a new defect.

## 3. The one-parameter proposal

For `r=1` and a nonzero integer vector `k`, (1.4) is

\[
 F(X-Tk)=0,\qquad Y=\beta Z^k.                       \tag{3.1}
\]

At every deck value `T=2 pi i ell` it contains

\[
 (X,T;Y,Z)=(a+2\pi i\ell k,2\pi i\ell;\beta,1).    \tag{3.2}
\]

More strongly, it contains the full germ (1.5).  Nevertheless the
Ax--Schanuel weakly special conclusion is only the deliberately inserted
direction `(k,1)`.  Its quotient coordinate is

\[
 (A,B)=(X-kT,YZ^{-k}),                               \tag{3.3}
\]

and (3.1) becomes exactly `F(A)=0, B=beta`.

This also explains why applying weak Zilber--Pink or a theorem on families
of atypical loci cannot add arithmetic information here.  The entire
family is already a split weakly special product after (1.6).  Recent
effective geometric Zilber--Pink results for flat connections organize
such weakly special families, but do not make the quotient point algebraic;
see Baldi--Urbanik,
[*Effective atypical intersections and applications to orbit closures*](https://arxiv.org/abs/2406.16628).

## 4. Classification of the failed mechanism

The same proof covers every promotion made solely from

1. new additive parameters `T_j`;
2. integral linear replacements `X=A+KT`; and
3. the forced monomial replacements `Y=BZ^K`.

These are precisely integral shears of the exponential algebraic group.
Adding more parameters, stacking several branch directions, or taking a
different integral basis merely changes `K`; it never changes (1.8).

The coefficient restriction matters.  A nonintegral rational matrix can
be made integral after a finite Kummer cover, and then splits by the same
argument.  Thus finite Kummer levels also do not escape the theorem.

## 5. Consequence for the geometric frontier

Positive-dimensionality alone is not the missing bridge.  A useful family
must fail to split after every graph-preserving integral shear.  In
particular it must retain the selected divisor in the transverse quotient,
not merely transport it along a freely adjoined weakly special factor.

The smallest surviving target is consequently the order-one condition of
Note 2055:

\[
 N(H)\in(H),\qquad H_0=UF,qquad v_F(H_0)=1,          \tag{5.1}
\]

with a nonzero horizontal monodromy component.  Unlike (1.4), (5.1) couples
the selected divisor to the monodromy operator before quotienting.  It would
force `D_kF(a)=0` and hence arity descent.  The new dichotomy is exact:

\[
 \boxed{\text{integral-shear suspension}}
 \Longrightarrow\text{split defect-one product},
\]

whereas

\[
 \boxed{\text{non-split order-one monodromy descent}}
 \Longrightarrow D_kF(a)=0
 \Longrightarrow\text{contradiction}.               \tag{5.2}
\]

The second arrow is proved; construction of its hypothesis remains open.

