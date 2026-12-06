# High-weight Frobenius suppression does not apply to the holomorphic packet

## Status

`INDEX AUDIT / NO-GO`.  Sprang's depletion identity multiplies an
`x^k y^r` moment by `p^k` in its Frobenius correction.  It is tempting to
put the modular weight in `k` and conclude that the correction vanishes at
low `p`-adic precision.  That indexing is wrong for the present packet.

The row

\[
 P_w(t)=\frac{\wp^{(w-2)}(t)}{(w-1)!}                       \tag{0.1}
\]

is the holomorphic Eisenstein--Kronecker series with classical indices
`e_(0,w)`.  In Sprang's moments it is therefore in the `k=0`, `r=w-1`
direction.  The Frobenius correction has factor `p^0=1`, not `p^w`.
Consequently Frobenius remains present in `B_0 mod 59^3` and
`C_1 mod 59^2`.

## 1. The exact depletion formula

Let `mu` be the two-variable measure obtained from the Poincare theta
function and let `mu^(p)` be its restriction to `Z_p^x x Z_p`.  Sprang,
Theorem 11.1, gives

\[
 \int f(x,y)d\mu^{(p)}
 =\int f(x,y)d\mu-
  \operatorname {Frob}^*\int f(px,y)d\mu .                 \tag{1.1}
\]

Hence for

\[
 M_{k,r}=\int x^k y^r d\mu                                  \tag{1.2}
\]

one has

\[
 M^{(p)}_{k,r}=M_{k,r}-p^k\operatorname {Frob}^*M_{k,r}.    \tag{1.3}
\]

This formula really does suppress Frobenius for large **first** index `k`.
The question is which index carries (0.1).

## 2. Index alignment

Sprang starts from the classical Eisenstein--Kronecker series

\[
 \widetilde e_{a,b}(t,t';\tau)
 \sim\sum_{\gamma}
 \frac{(\overline t+\overline\gamma)^a}{(t+\gamma)^b}
 \langle\gamma,t'\rangle .                                 \tag{2.1}
\]

His geometric series `D E^(k,r+1)` corresponds to these two indices and
satisfies

\[
 D E^{k,r+1}=\int x^k y^r d\mu .                            \tag{2.2}
\]

On the other hand, differentiating the Weierstrass expansion gives

\[
 \frac{\wp^{(w-2)}(t)}{(w-1)!}
 =\text{a fixed sign/unit times }
   \sum_{\gamma}(t+\gamma)^{-w}.                            \tag{2.3}
\]

Thus (0.1) has numerator index `a=0` and denominator index `b=w`:

\[
 k=0,\qquad r=w-1.                                         \tag{2.4}
\]

The large modular weight sits in the second moment variable, while
depletion in (1.1) restricts and scales the first variable.

## 3. Consequence for `B_0` and `C_1`

Substituting (2.4) into (1.3) gives

\[
 M^{(p)}_{0,w-1}
 =M_{0,w-1}-\operatorname {Frob}^*M_{0,w-1}.                \tag{3.1}
\]

There is no positive power of `59`.  Shifting the modular weight by `58`
changes the exponent of `y`, not that of `x`, so the first Mahler divided
difference still contains

\[
 \frac{(1-\operatorname {Frob}^*)M_{0,w+57}
       -(1-\operatorname {Frob}^*)M_{0,w-1}}{59}.           \tag{3.2}
\]

Therefore neither `B_0 mod 59^3` nor `C_1 mod 59^2` can be computed from
the original fibre by discarding Frobenius.  One must evaluate the
regularized Poincare-theta moments on the canonical degree-59 quotient as
well, or retain the mapping cone before evaluation.

## 4. General lesson

The total modular weight `k+r+1` does not determine the depletion valuation;
only the exponent of the variable restricted to `Z_p^x` does.  A
high-weight argument is valid only after fixing the two Eisenstein--Kronecker
indices.  For nearly holomorphic components with large first index it may
remove Frobenius at finite precision.  It does not do so for the
holomorphic `wp`-derivative packet used here.

This confirms, rather than weakens, Notes 523 and 528: the finite Katz
certificate still needs the Frobenius quotient or a filtered Hecke--Riesz
comparison preserving the full Fitting/Yoneda data.

