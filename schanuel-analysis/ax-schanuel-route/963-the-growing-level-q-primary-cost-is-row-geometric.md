# The growing-level Q-primary cost is row-geometric

Status: THEOREM for the `Q`-primary denominator of the primitive component
Gram; REDUCTION of the bad-level audit to fixed primes and the global
residual coupling.

Let `Q>3` be prime, different from the fixed Katz prime 7, and let

    k_i=K+6i,  0<=i<r,
    Q^2-1>=r.

The level-`Q` Eisenstein--Kronecker component of weight `k` has the standard
torsion normalization `Q^k`.  At first sight its product over a moving
weight window has size `Q^(Theta(r^2))`.  This note records why that term is
not a bad-level loss.

## 1. The large Q power is exactly row-geometric

Write `F_i` for the unscaled component row and

    F_i^int=Q^(k_i)F_i.                              (1.1)

For the conjugation permutation `J_Q` of Note 962,

    G_(i,j)=F_i J_Q F_j^t,
    G^int_(i,j)=Q^(k_i+k_j)G_(i,j).                  (1.2)

Consequently

    det G^int=Q^(2 sum_i k_i) det G.                 (1.3)

The factor in (1.3) is a product of independent row and column scalars.  It
is the change of trivialization of the Hodge/determinant line and is exactly
product-formula neutral.  It must neither be counted as finite loss nor as
archimedean gain.  This differs from a Bernoulli antidiagonal normalization,
which need not split by rows and columns.

## 2. The residual Q-primary constant-term denominator

The constant term is a multiple of `B_k(a/Q)/k`.  The Bernoulli polynomial
identity gives

    Q^k B_k(a/Q)
      =sum_(j=0)^k binom(k,j) B_j a^(k-j) Q^j.        (2.1)

By von Staudt--Clausen, `v_Q(B_j)>=-1`, with a possible denominator `Q`
only when `Q-1` divides `j`.  For every `j>=1`, the factor `Q^j` in (2.1)
removes it; the `j=0` term is integral.  Hence

    v_Q(Q^k B_k(a/Q))>=0,
    v_Q(Q^k B_k(a/Q)/k)>=-v_Q(k).                    (2.2)

The nonconstant torsion Fourier coefficients are integral in the same
`Q^k` normalization: they are divisor sums with root-of-unity coefficients
in the integral cyclotomic lattice.  Passing to the primitive residue basis
uses no Fourier idempotent and introduces no `1/Q` matrix.

## 3. Window cost

Because `Q` is prime to 6, the progression `K+6i` meets each class modulo
`Q^a` at most `r/Q^a+1` times.  Therefore

    sum_(i<r) v_Q(k_i)
      <= sum_(a>=1)(r/Q^a+1_(Q^a<=K+6r))
      =O(r/Q+log_Q(K+r)).                            (3.1)

The Gram uses the normalization on both sides, so its residual `Q`-primary
logarithmic cost is

    O((r/Q+log_Q(K+r)) log Q).                       (3.2)

Choosing `Q=Theta(sqrt(r))` and `K=O(r)` makes (3.2)

    O(sqrt(r) log r+log r)=o(r^2).                   (3.3)

Thus the growing level does not consume the positive quadratic `p=7`
surplus of Notes 960 and 962.  The same conclusion holds for the factor 2,
whose normalization is fixed and can be included once in the base lattice.

## 4. Remaining scope

This closes only the growing `Q`-primary normalization.  It does not bound
the fixed bad primes of the elliptic curve, factorial/regularization cones
that are already present at level one, or the height of the final
specialization-sensitive morphism to the circuit residual.  Those terms
must be compared with the corrected surplus `(7 log 7/48)N^2` from Note
960.  In particular an `O(N^2)` fixed-place term cannot be discarded merely
because it is `o(N^2 log N)`.

The checker `tools/check_growing_level_q_primary_cost.py` verifies (2.1)--
(2.2) in exact rational arithmetic and the progression count (3.1).
