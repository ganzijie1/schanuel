# The depth-two terminal flag is a shifted harmonic Hankel determinant

## 1. A universal Bezout--Hankel factorization

Let

\[
 f(T)=a(T)^2=\sum_{n\ge0}f_nT^n,qquad
 g(T)=f(T)^{-1}=h(T)^2=\sum_{n\ge0}g_nT^n.       \tag{1.1}
\]

The reversed-column terminal kernel obtained by truncating multiplication
by `g` and then measuring the first omitted coefficients after
multiplication by `f` has universal entries

\[
 B_{m,r}=\sum_{l=0}^{r}g_l f_{m+r+1-l}
        =\sum_{c=0}^{r}f_{m+c+1}g_{r-c}.         \tag{1.2}
\]

For its leading `d x d` block, define

\[
 H_f=(f_{m+c+1})_{0\le m,c<d},\qquad
 U_g=(\mathbf1_{c\le r}g_{r-c})_{0\le c,r<d}.  \tag{1.3}
\]

Then

\[
                         B=H_fU_g.               \tag{1.4}
\]

Since `g_0=1`, `U_g` is unit upper triangular. Consequently

\[
 \boxed{
 \det(B_{m,r})_{0\le m,r<d}
 =\det(f_{i+j+1})_{0\le i,j<d}.}                \tag{1.5}
\]

This identity is valid for any pair of reciprocal formal series with
constant coefficient one. It explains why the leading terminal flags can
remain nonzero even when individual higher-order reciprocal-logarithm
coefficients vanish.

## 2. The depth-two coefficients are shifted harmonic numbers

Because

\[
 a(T)=\sum_{n\ge0}{(-1)^n\over n+1}T^n,
\]

one has

\[
 f_n=(-1)^n\sum_{k=0}^n{1\over(k+1)(n-k+1)}
    =(-1)^n{2H_{n+1}\over n+2}.                 \tag{2.1}
\]

After fixed row and column signs, (1.5) is therefore

\[
 \boxed{
 \det\left({2H_{i+j+2}\over i+j+3}\right)_{0\le i,j<d}.} \tag{2.2}
\]

Thus the leading FACE-2 terminal flag is a completely explicit shifted
harmonic-number Hankel determinant.

## 3. A one-sign-change moment formulation

Put

\[
                         c_n={2H_{n+1}\over n+2}. \tag{3.1}
\]

The elementary beta-integral identities give

\[
 c_n=2\int_0^1t^{n+1}\log{t\over1-t}\,dt.       \tag{3.2}
\]

Let

\[
 q(t)={\log(t/(1-t))\over2t-1}.                 \tag{3.3}
\]

The removable value at `t=1/2` is positive, `q(t)>0` on `(0,1)`, and
`q(1-t)=q(t)`. Hence the shifted sequence in (2.2) is the moment sequence
of

\[
 d\sigma(t)=4t^2\left(t-{1\over2}\right)q(t)dt. \tag{3.4}
\]

This is a Christoffel transform at `1/2` of the positive measure

\[
                         d\rho(t)=4t^2q(t)dt.    \tag{3.5}
\]

The standard Christoffel determinant formula yields

\[
 \det(c_{i+j+1})_{0\le i,j<d}
 =(-1)^d p_d^{(\rho)}(1/2)
   \det\left(\int_0^1t^{i+j}d\rho(t)\right)_{i,j<d}, \tag{3.6}

up to the positive monic normalization convention. The second factor is
strictly positive. Therefore the exact remaining scalar assertion is

\[
                         p_d^{(\rho)}(1/2)\ne0.  \tag{3.7}

The measure `rho` is itself the double Christoffel transform by `t^2` of
the measure with symmetric positive density `q(t)`. This symmetry and the
confluent Christoffel formula at the exterior endpoint `0` are the natural
route to (3.7).

## 4. What finite evidence says, and what it does not say

Exact calculation through `d=9` gives the sign pattern

\[
                         +,--,++ ,--,++ ,\ldots, \tag{4.1}
\]

equivalently `(-1)^(d(d-1)/2)` after the fixed coefficient signs, and no
leading determinant vanishes. The corresponding depth-two terminal
kernels have the same nonzero leading flags.

However, arbitrary selected-column flag minors of the depth-two kernel do
vanish already in small orders. Therefore FACE-2 cannot be justified by
claiming unrestricted total positivity of `h(T)^2`. The proof must use:

1. the leading harmonic Hankel normality (3.7); and
2. the precise Ferrers candidate prefix, which may combine adjacent
   leading flags but must not request an arbitrary zero flag.

Note 1309 proves (3.7) in every degree by a double-Christoffel parity
argument.  Thus the leading scalar flags are now closed uniformly.  The
remaining gate is only the second item above: compatibility with the
precise Ferrers candidate prefix.
