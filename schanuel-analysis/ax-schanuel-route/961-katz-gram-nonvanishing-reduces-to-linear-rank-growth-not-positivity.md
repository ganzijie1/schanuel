# Katz Gram nonvanishing reduces to linear rank growth, not positivity

Status: THEOREM for generic nonvanishing and the adaptive-minor criterion;
BARRIER to importing positivity from the unnormalized Eisenstein spectrum;
TARGET for linear rank growth of the specialized Katz functional.

Let `L` be the specialized Katz moment functional on `Q_7[q]` and put

    phi_i(q)=binom(q,i),
    G_(i,j)=L(phi_i phi_j).                            (1.1)

This is the infinite binomial Gram matrix whose leading blocks occur in
Note 960.

## 1. The leading Gram determinant is not a universal identity

For every `r`, specialize the functional to

    L_r(f)=sum_(a=0)^(r-1) f(a).

The evaluation matrix

    V_(a,i)=binom(a,i),  0<=a,i<r,

is lower unitriangular.  Hence

    G_r=V^t V,
    det G_r=1.                                        (1.2)

Therefore `det G_r`, viewed as a polynomial in the moments of `L`, is not
identically zero.  Its vanishing cuts out a proper determinantal locus in
the space of moment functionals.  This proves generic nonvanishing, but not
nonvanishing of the fixed Katz specialization.

## 2. Infinite rank gives adaptive nondegenerate Gram spaces

Let `K` be a field of characteristic different from two and define the
symmetric bilinear form

    B(f,g)=L(fg)                                      (2.1)

on `K[q]`.  If `B` has infinite rank, then for every `r` there is an
`r`-dimensional polynomial subspace on which `B` is nondegenerate.

Proof: a nonzero symmetric form in characteristic not two has a vector `v`
with `B(v,v)!=0`; otherwise polarization would make the form zero.  Split
off `Kv`.  Its orthogonal complement still has infinite rank, and induction
constructs an orthogonal nonisotropic basis of arbitrary finite length.

After expanding these polynomials in the binomial basis, one obtains finite
index sets `I_r,J_r` for which

    det(G_(i,j))_(i in I_r,j in J_r) != 0.            (2.2)

Thus a Katz functional of infinite Hankel rank always supplies arbitrarily
large nonzero adaptive minors.  Leading-principal nonvanishing is stronger
than the proof route actually needs.

## 3. The quantitative condition needed by the Pade ledger

Define the binomial rank profile

    rho(m)=rank (G_(i,j))_(0<=i,j<m).                 (3.1)

To replace the leading `r` by `r` block without changing the critical
`N^2 log N` ledger, it is enough to prove a constant `C` such that

    rho(Cr)>=r                                        (3.2)

for all sufficiently large `r`, together with a controlled change from the
selected polynomial basis to the full-staircase quotient.  Indices bounded
by `Cr` retain quadratic complete-ordering depth and add only the already
budgeted linear-scale degree/height.  Mere infinite rank gives no bound on
how large the selected degrees are and is therefore insufficient.

Condition (3.2) is a finite-complexity statement about one specialized
Amice transform.  Equivalently, it excludes rational approximants to that
transform whose numerator and denominator degrees are both `O(r)` and whose
contact order is superlinear in `r`.  It is substantially narrower than
proving every leading Katz Gram determinant nonzero.

## 4. Why the old positive spectrum is not yet the same proof

The positive Stieltjes representation in Note 402 applies to the raw
nonconstant odd Eisenstein moments.  The primitive Euler/Bernoulli
normalizations needed for the arithmetic determinant are antidiagonal and
are not products of independent row and column factors.  Note 429 already
shows at order two that reciprocal-gamma normalization can reverse the sign
of a positive moment determinant.

Consequently that positivity proves (3.2) only after an exact identification
of its rational determinant line with (1.1).  No such identification is
currently present.  Treating the two Gram matrices as equal would repeat the
normalization error excluded in Notes 403 and 439.

The next viable theorem is therefore either:

1. prove the linear rank-growth bound (3.2) directly for the Katz Amice
   transform; or
2. construct an exact row/column-factorizable comparison with a positive
   spectral moment functional.

Update: Note 962 realizes the second option for the vector-valued Ax route.
The complete primitive component packet has an integral conjugation
permutation `J_Q`; its Gram `F J_Q F^t` is positive definite at a real Tate
test point and retains the same componentwise Katz differences.  Thus the
scalar rank-growth target in this note is no longer needed for that packet,
although it remains open for a single scalar Katz measure.

The checker `tools/check_katz_gram_generic_nonvanishing.py` verifies the
unitriangular specialization (1.2) and demonstrates that nonseparable
antidiagonal normalization need not preserve Gram signs.
