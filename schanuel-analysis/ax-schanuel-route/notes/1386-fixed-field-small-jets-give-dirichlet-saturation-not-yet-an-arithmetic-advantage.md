# Fixed-field small jets give Dirichlet saturation, not yet an arithmetic advantage

## 1. The fixed-lattice problem

Let `E_D` be an `N_D`-dimensional `K`-space of ambient global sections,
equipped with an `O_K`-lattice `Lambda_D` and norms at every archimedean
place.  At the distinguished embedding containing the numerical point `p`,
write

\[
 J_{D,T}:E_D\otimes_K\mathbb C\longrightarrow\mathbb C^{R_T},
 \qquad R_T={T+n-1\choose n},                            \tag{1.1}
\]

for all leaf derivatives of order less than `T`, with any fixed factorial
normalization.  Put `d=[K:Q]`, and let `Lambda_op(D,T,p)` bound the operator
norm of (1.1) on coefficient vectors whose distinguished archimedean norm
is at most one.

This setup uses genuinely constant algebraic coefficients.  The entries of
`J_{D,T}` may be transcendental because they are evaluated at `p`; no claim
below treats those entries or their values as algebraic numbers.

## 2. The Dirichlet--Minkowski budget

The number of lattice points whose coefficient vectors have norm at most
`H` at every archimedean embedding is, up to constants depending on the
fixed lattice,

\[
                              \asymp H^{dN_D}.            \tag{2.1}
\]

Their numerical jet vectors lie in a complex box of radius at most
`Lambda_op H`.  Covering that box by boxes of radius `epsilon` and applying
the pigeonhole principle to two lattice points gives a nonzero
`s in Lambda_D` with coefficient height `O(log H)` and

\[
 \|J_{D,T}s\|\ll
 \Lambda_{\rm op}(D,T,p)
 H^{-\sigma_{D,T}},
 \qquad
 \sigma_{D,T}={dN_D\over2R_T}-1,                        \tag{2.2}
\]

provided `dN_D>2R_T`.  Constants and replacing `H` by `2H` do not affect
the exponent.  If the real span of the numerical jet image has proven
dimension `s_eff<2R_T`, then `2R_T` may be replaced by `s_eff`.  Merely
knowing that the map is complex-linear does not remove the factor two for
`K=Q`: rational coefficients supply real variables, whereas each general
complex jet gives two real conditions.

Formula (2.2) is the universal homogeneous simultaneous-approximation
exponent.  It uses no cofactor, excess line, or special geometry.

## 3. Interaction with the superlinear order

In the normal-monomial comparison model,

\[
 N_D\sim {D^{n+1}\over(n+1)!}.
\]

Choose a fixed `lambda>0` with

\[
                         R_T\sim\lambda N_D.             \tag{3.1}
\]

Then

\[
 T\sim {\lambda^{1/n}\over(n+1)^{1/n}}D^{1+1/n},
 \qquad
 \sigma_{D,T}\longrightarrow {d\over2\lambda}-1.       \tag{3.2}
\]

Thus superlinear order and polynomial smallness can coexist.  Over `Q`, one
must take `lambda<1/2`; this lowers only the constant in `T`, not its
superlinear exponent.  At the complex dimension-count boundary
`lambda approximately 1`, however, the `Q`-exponent is negative, so the
fact that `N_D>R_T` over `C` does not by itself yield a small nonzero
rational vector.

For a fixed number field of degree `d>1`, the extra Minkowski embeddings
increase the exponent in (3.2).  This is ordinary number-field
approximation: the other conjugates are allowed size `H` while the selected
embedding becomes small.  It is not evidence that the geometric cokernel
has supplied additional vanishing.

The operator factor in (2.2) is also essential.  In a simultaneous limit
in `D`, smallness begins only after

\[
                 \sigma_{D,T}\log H>log\Lambda_{\rm op}(D,T,p).       \tag{3.3}
\]

No uniform conclusion follows until the norms of the numerical jet map are
bounded.

## 4. What an excess or cokernel would have to prove

Let `r_{D,T}` be the complex rank of the numerical jet map.  Its real image
dimension is at most `2r_{D,T}`, so a proven rank defect permits

\[
                 \sigma\ge {dN_D\over2r_{D,T}}-1.        \tag{4.1}
\]

This would be a genuine gain only if geometry proves
`r_{D,T}<R_T` (or proves still fewer independent real constraints) for the
fixed section space and the numerical point.

The source surplus `N_D>R_T` and the moving `K(V)`-kernel of Notes
1379--1380 do not prove such a target rank defect.  They produce a complex
kernel after allowing moving or complex coefficients; generically the jet
map may still have full target rank `R_T`.  Consequently the currently
known excess/cofactor information does not improve (2.2).  The available
small-jet vector is exactly at universal Dirichlet saturation.

## 5. Minimal saturation and failure examples

For one real irrational number `theta`, the map

\[
                         (a,b)\mapsto a+b\theta           \tag{5.1}
\]

has two integer variables and one real constraint.  Dirichlet gives order
`H^{-1}`; for a badly approximable `theta`, such as the golden ratio, a
matching lower bound `cH^{-1}` holds.  No geometric advantage is present.

The complex factor two is already decisive for

\[
                         (a,b)\mapsto a+b(\pi+i).         \tag{5.2}
\]

If `b` is nonzero, the imaginary part has absolute value at least one; if
`b=0`, then `|a|>=1`.  Hence no nonzero integer vector has value smaller
than one.  Two rational variables against one complex constraint are at the
zero-exponent boundary, despite `pi+i` being transcendental.

These examples show that dimension must be counted over `R`, not only over
`C`, and that the exponent in (2.2) cannot be improved from dimension data
alone.

## 6. Why the product formula is still unavailable

For `s in E_D(K)`, its coefficients and their heights are algebraic.  But
the jet values

\[
                         (D^\alpha s)(p)                 \tag{6.1}
\]

are generally transcendental.  The product formula and Liouville lower
bounds cannot be applied to (6.1).  Smallness in (2.2), by itself, therefore
does not create a contradiction.

A valid arithmetic completion must first produce a nonzero algebraic
quantity: for example by evaluating at controlled algebraic approximants,
forming an algebraic interpolation determinant, or comparing (6.1) with an
algebraic number with an error smaller than its product-formula lower bound.
Every conjugate and denominator must then be controlled.  Replacing the
transcendental jet value by an algebraic symbol without such a comparison
would be invalid.

## 7. Conclusion

The fixed-number-field section-space route does rigorously give algebraic
coefficient vectors with superlinear-order jets that are polynomially small,
after reducing the constant so that `dN_D>2R_T` and paying the operator norm
in (3.3).  This is a useful positive statement.  At present it is exactly a
universal Dirichlet--Minkowski approximation result: no proven cokernel rank
defect improves its exponent, and its small values are transcendental, so
the product formula supplies no lower bound.

Run

```text
python tools/check-fixed-field-jet-dirichlet-budget.py
```

The checker audits the exact dimension exponent and the two minimal
saturation examples.
