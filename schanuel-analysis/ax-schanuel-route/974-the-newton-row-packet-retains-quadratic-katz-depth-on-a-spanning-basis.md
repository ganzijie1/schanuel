# The Newton-row packet retains quadratic Katz depth on a spanning basis

Status: THEOREM for the complete finite-place flag and its bounded-height
spanning packet; TARGET for identification with the complex Padé evaluation
map.

Note 960 gives the exact factorization

    K_r=D_r G_r D_r,
    D_r=diag(d_0,...,d_(r-1)),
    d_i=7^i i!.                                          (1.1)

Put

    e_i=v_7(d_i)=i+v_7(i!),
    E_r=sum_(i<r)e_i=k_r/2.                              (1.2)

The cross-adjugate of Note 967 retains only the highest invariant factor.
To retain the quadratic sum `E_r`, keep all standard Newton rows as an
adelic flag.

## 1. Simultaneous row hits

Assume `det G_r!=0`, as proved for the primitive-component Gram in Note 962.
For a coefficient vector `v`, define the nonzero linear forms

    L_i(v)=(G_r D_r v)_i.                                (1.3)

Then

    (K_r v)_i=d_i L_i(v).                                (1.4)

Use the moment curve

    v(t)=(1,t,...,t^(r-1)),       t in Z.                (1.5)

Every `L_i(v(t))` is a nonzero polynomial of degree at most `r-1`, so the
union of their integer zero sets has cardinality at most `r(r-1)`. Among

    0<=t<=r^2+r                                         (1.6)

there are therefore more than `r` good values for which every
`L_i(v(t))` is nonzero. Choose any `r` distinct good values
`t_1,...,t_r`. Their vectors form a Vandermonde basis.

At the selected `7`-adic place, integrality of `G_r D_r` gives, for every
good value,

    v_7((K_r v(t))_i)>=e_i,

and no coordinate is zero. Consequently

    sum_(i<r) v_7((K_r v(t))_i)>=E_r=k_r/2.              (1.7)

Thus every member of a spanning basis has the same raw quadratic full-flag
divisibility. No Smith generator and no unknown highest direction is
selected. Note 976 records the essential normalization warning: common row
factors also enter the determinant `Delta_L`, so the invariant
subspace-theorem gain is the middle partial-slope surplus, not the raw sum
in (1.7).

## 2. Exact asymptotic

Legendre's formula gives

    E_r=sum_(i<r)(i+v_7(i!))
       =(7/12)r^2+O(r log r).                            (2.1)

For the total paired Padé rank `N=2r`, this is

    E_r=(7/48)N^2+O(N log N).                            (2.2)

This is the raw finite exponent underlying the corrected ledger in Note
960. It becomes a genuine normalized subspace-theorem source only after
passing to the middle Newton exterior polygon of Note 976.

## 3. Height of the universal packet

For `t` in (1.6),

    log ||v(t)||=O(r log r).                             (3.1)

There are only `r^2+r+1` candidates, so the packet cardinality contributes
`O(log r)`. Both are `o(r^2)`. The choice of the good `t_j` may depend on
the actual Gram, but the candidate packet is fixed in advance and contains
a good Vandermonde basis for every invertible `G_r`.

Unlike the `F_7^r` packet of Note 972, this construction does not require a
finite-field complement large enough to avoid `r` hyperplanes. It avoids
exact zero hyperplanes over the characteristic-zero coefficient field,
which is what the product of local linear forms requires.

## 4. Remaining Katz--Padé identification

The vectors in (1.5) must now be sent through the same algebraic channel
map whose complex realization is the full-staircase Padé remainder. The
remaining equality to prove is a commutative square

    coefficient v  --K_r-->  finite Newton-row values
         | P_r                    | local forms
         v                        v
    algebraic packet --period--> complex Pade remainders. (4.1)

Note 969 supplies the all-rank cokernel frame and Note 958 supplies the
candidate invertible evaluation determinant. What is not yet proved is that
their transported `P_r` is exactly the left vertical map in (4.1) at every
place. Once (4.1) holds, (1.7) gives the quadratic finite part of the common
twisted-height inequality in Note 973.

The checker `tools/check_newton_row_spanning_packet.py` verifies the root
count, Vandermonde independence, exact forced valuations in sample integral
Gram matrices, and the asymptotic depth ledger.
