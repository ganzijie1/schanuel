# The balanced middle compound has a positive p=7 constant window

Status: THEOREM for the exact Pade leading quotient, its height constant,
and the comparison with the Katz middle slope; TARGET for one global
integral balanced-compound morphism.  This is a scalar alternative to the
nonlinear exceptional-subvariety exit of Notes 980--983.

Assume `r=2k`.  Let `P_r(x)` be the quotient Pade matrix of Notes 975--978,
and put

    I={0,...,k-1},          J={r-k,...,r-1}.             (1.1)

The rows in `I` are the lowest-order Pade rows, while `J` is a coordinate
realization of the top Newton half after independent integral changes on
the two sides.

## 1. The balanced quotient has order zero

Note 977 gives

    ord_x det P_r[I,J]
      =sum_(i in I)(2r-i)+binom(k,2)=2rk,               (1.2)

whereas

    ord_x det P_r=2r^2.                                 (1.3)

Since `2k=r`, the rational function

    q_r(x)=det(P_r[I,J])^2/det(P_r)                     (1.4)

has order zero at `x=0`.  Every determinant in (1.4) has its prescribed
sign, so `q_r(0)>0`.

Write `F_m=product_(j=1)^(m-1)j!`.  The two leading Cauchy--Binet factors
in Note 977 give, for the consecutive sets (1.1),

    lc det P_r[I,J]
      =F_k^3 F_(3k)/(F_(2k)F_(4k)),                    (1.5)

up to the sign `(-1)^k`, while

    lc det P_r=F_(2k)^4/F_(4k)^2.                      (1.6)

Consequently

    q_r(0)=F_k^6 F_(3k)^2/F_(2k)^6.                    (1.7)

The square root

    F_k^3 F_(3k)/F_(2k)^3                              (1.8)

is MacMahon's product for plane partitions in a `k by k by k` box.
In particular (1.7) is a positive integer; its finite-place height is
exactly its archimedean logarithm.

## 2. Exact quadratic height constant

The Barnes expansion of `log F_m` in (1.7) cancels every `r^2 log r`
term and gives

    log q_r(0)
      =((9/4)log 3-3log 2)r^2+O(r log r).              (2.1)

Set

    c_P=(9/4)log 3-3log 2=0.392436... .                (2.2)

The all-minor chamber of Note 978 shows at the common small positive
specialization that the archimedean quotient differs from (1.7) only by a
bounded factor after its common `x`-order is cancelled.  The rational
specialization still has to be treated in one primitive adelic metric;
the pointwise archimedean bound alone does not prove that its remaining
finite height is `o(r^2)`.

## 3. Comparison with the middle Katz line

Let `a_0<=...<=a_(r-1)` be the complete p=7 Katz Smith slopes and let

    A=sum_i a_i,       A_top=sum_(i=k)^(r-1)a_i.

The integral balanced line

    (det H_top)^2 tensor (det V)^(-1)                   (3.1)

has selected finite degree

    2A_top-A=2S_(r,k)
      =(7/24)r^2+O(r log r).                            (3.2)

Hence its p=7 logarithmic contribution is

    c_K r^2+O(r log r),
    c_K=(7/24)log 7=0.567557... .                       (3.3)

Subtracting (2.2) leaves the strict constant

    gamma=c_K-c_P
      =(7/24)log 7-(9/4)log 3+3log 2
      =0.175120... >0.                                 (3.4)

Thus the balanced middle compound has enough intrinsic p=7 degree to pay
for the exact Pade leading height.  This comparison uses neither rational
shrinking nor a raw determinant factor.

## 4. Exact remaining global statement

The calculation becomes a product-formula contradiction if one constructs
one integral metrized line morphism whose

1. selected finite realization is (3.1), with degree (3.2);
2. complex realization is the balanced quotient (1.4);
3. rational-specialization, factorial, primitive-component and chart
   transitions have total height `o(r^2)`; and
4. top Smith planes can be moved to the row/column positions (1.1) by the
   same global cross-Fitting packet, not by unrelated local scalar choices.

Under these four conditions, plus the requirement that the two local
representatives are one counterexample-dependent algebraic section, a
nonzero section violates the product formula by `gamma r^2+o(r^2)`.  Its zero branch gives an exact middle-compound
rank drop, which must then be propagated to an exponential germ before
Ax--Schanuel is invoked.  Items 1--4 are not consequences of the numerical
constant comparison; the coefficient correspondence is an additional
essential condition, isolated in Note 987.

This route avoids asking a finite packet to escape an arbitrary nonlinear
Evertse--Ferretti exceptional subvariety.  It also explains why the middle
exterior power is essential: the integral balance `(top line)^2/det`
exists exactly at `k=r/2` and records `2S_(r,k)`.

The checker `tools/check_balanced_middle_compound_window.py` verifies the
order cancellation, exact factorial quotient in small ranks, MacMahon
integrality, the Barnes-limit constant, and the strict inequality (3.4).
