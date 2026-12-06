# The paired full-staircase determinant formula is an all-rank theorem

Status: THEOREM.

This note proves the determinant formula conjectured in Note 951.  No
finite-rank interpolation is used in the proof.

## 1. The parameter determinant

Put `n=2s` and

    A_(r,j)=1/(j-r)!  if j>=r, and 0 otherwise,
    0<=r<s, 0<=j<n.

For a parameter `t`, let

    T(t)_(k,j)=(-t)^(k-j) binom(k,j)  if k>=j, and 0 otherwise.

Thus `T(t)` is multiplication by `exp(-t z)` modulo `z^n`, in the
divided-power basis.  Define

    f_s(t)=det [ A ; A T(t) ].                         (1.1)

We prove

    |f_s(t)| = t^(s^2) (F_s^2/F_(2s))^2,             (1.2)

where `F_m=product_(j=1)^(m-1) j!`.

## 2. The finite expansion gives degree at most s^2

Expand (1.1) first along the top `s` rows.  If the bottom block uses a
column set `K` of size `s`, expand its minor by Cauchy--Binet:

    det((A T(t))_K)
      = sum_J det(A_J) det(T(t)_(J,K)).               (2.1)

Every nonzero minor on the right is homogeneous in `t`, of degree

    sum(J)-sum(K),                                    (2.2)

because every entry in row `j` and column `k` has degree `j-k`.
For two `s`-subsets of `{0,...,2s-1}`,

    sum(J) <= s+...+(2s-1),
    sum(K) >= 0+...+(s-1).

Their difference is at most `s^2`.  Hence

    deg f_s <= s^2.                                   (2.3)

## 3. The infinite tail gives vanishing order at least s^2

Replace the finite multiplication matrix by the infinite matrix for
multiplication by `exp(-t z)`.  For `0<=r<s`, the resulting row functional is

    P |-> D^r(exp(-t z)P)(1)
       = exp(-t) (D-t)^r P(1).                        (3.1)

It is therefore a linear combination of the top rows of (1.1).  Subtract
that combination from the corresponding bottom row.  The determinant is
unchanged, and the new bottom block is minus the discarded tail

    R_(r,j) = - sum_(ell>=2s)
                 1/(ell-r)! (-t)^(ell-j) binom(ell,j).       (3.2)

This identity is in `Q[[t]]`; convergence is not needed.

For a bottom column set `K`, Cauchy--Binet applied to (3.2) uses an
`s`-subset `L={ell_1<...<ell_s}` of `{2s,2s+1,...}`.  Every such term has
valuation

    sum(L)-sum(K)
      >= [2s+(2s+1)+...+(3s-1)]-sum(K).               (3.3)

The largest possible `sum(K)` is `s+...+(2s-1)`.  Consequently every term
in the Laplace expansion of the full determinant has valuation at least

    [2s+...+(3s-1)]-[s+...+(2s-1)] = s^2.             (3.4)

Thus

    ord_(t=0) f_s >= s^2.                              (3.5)

Together, (2.3) and (3.5) show that `f_s(t)` is a constant times
`t^(s^2)`.

## 4. The extreme coefficient

There is only one way to attain degree `s^2` in the finite expansion:

    K={0,...,s-1},  J={s,...,2s-1}.

The complementary top-row columns are also `{s,...,2s-1}`.  Hence the
absolute value of the leading coefficient is

    det(A_(rows 0..s-1, columns s..2s-1))^2
      * det(binomial(s+i,j))_(0<=i,j<s).              (4.1)

The last determinant is one: its columns are the polynomial basis
`binomial(X,j)` evaluated at the consecutive integers `s,...,2s-1`, so the
Vandermonde numerator and the factors `j!` cancel.

For the first determinant, factor `1/(s+j)!` from column `j`.  What remains
is the alternant of the monic falling-factorial polynomials

    (s+j)_r=(s+j)!/(s+j-r)!,  0<=r<s.

Therefore

    |det(1/(s+j-r)!)|
      = [product_(0<=p<q<s)(q-p)]/[product_(j=0)^(s-1)(s+j)!]
      = F_s^2/F_(2s).                                 (4.2)

Equations (4.1)--(4.2) prove (1.2).

## 5. Return to the evaluation point x

Let `A(x)_(r,j)=x^(j-r)/(j-r)!`, let

    R_x=diag(x^(-r))_(0<=r<s),
    D_x=diag(x^j)_(0<=j<2s).

As identities over `Q[x,x^(-1)]`,

    A(x)=R_x A(1) D_x,
    D_x T(1)=T(x) D_x.                                (5.1)

It follows that

    det[A(x); A(x)T(1)]
      = det(R_x)^2 det(D_x) f_s(x)
      = x^(s^2) f_s(x).                               (5.2)

Using (1.2),

    |det[A(x); A(x)T(1)]|
      = x^(2s^2) F_s^4/F_(2s)^2.                     (5.3)

Replacing the bottom rows `D^r T(P)(x)` by
`(D+1)^r T(P)(x)` is a lower-triangular row operation with diagonal one.
Interleaving the top and bottom rows changes only the sign.  Thus (5.3) is
exactly the all-rank formula of Note 951.

The checker `tools/check_paired_pade_all_rank_lemma.py` verifies the finite
degree ledger, the two extreme minors, the scaling identity, and direct
symbolic instances.  These checks support but are not used in the proof.

## 6. Consequence and limit

The paired Pade determinant is now a proved nonzero object at every even
rank, with exactly `s` simultaneous remainder rows and with the exact
critical lattice constant.  This removes the finite-rank gap in Note 951.
It does not construct the nonsplit Katz--Bockstein/Airy chain map required
by Notes 956--957; that remains a separate arithmetic-geometric target.
