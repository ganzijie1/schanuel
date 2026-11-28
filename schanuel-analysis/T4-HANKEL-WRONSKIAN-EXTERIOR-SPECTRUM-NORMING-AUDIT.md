# Hankel--Wronskian exterior-spectrum norming audit

Date: 2026-11-28

## 0. Verdict

The determinant structure gives an exact improvement over the rectangular
bound in `T4-WRONSKIAN-INVERSE-INEQUALITY-BUDGET-AUDIT.md`, but it does not
give a uniform subcritical inverse inequality.

Write

```text
P(Z,W)=sum_(j=0)^B p_j(Z)W^j,       m_j=deg p_j+1,
f(z)=P(z,e^z),                      n=2r,
W_n(f)=det(f^(i+j))_(0<=i,j<n).                         (0.1)
```

For a profile `c=(c_0,...,c_B)` put

```text
|c|=sum_j c_j=n,       wt(c)=sum_j j c_j,
0<=c_j<=m_j,           delta(c)=sum_j c_j(m_j-c_j).    (0.2)
```

Then the actual exterior-power spectral bound is

```text
W_n(f)=sum_s h_s(z)e^(sz),
deg h_s <= Delta_s:=max_(|c|=n,wt(c)=s) delta(c),
M_ext(P,n):=sum_(h_s!=0)(deg h_s+1)
             <=sum_s(Delta_s+1).                       (0.3)
```

For generic coefficients with the fixed degree profile `(m_j)`, equality
holds in (0.3).  This is the determinant-specific Cauchy--Binet/compound
matrix answer: the huge number of Pluecker coordinates collapses to weight
spaces, but a weight space still carries a long Jordan string.

In the full box `m_j=A+1`, (0.2) becomes

```text
delta(c)=nA-sum_j c_j(c_j-1).                          (0.4)
```

The second term is only a collision penalty.  It does not change the active
power in a broad-mode packet.  For the compatible family `B=2n-1`, every
sum of `n` distinct nodes occurs, and

```text
M_ext >=(n(B-n+1)+1)(nA+1)=(n^2+1)(nA+1).             (0.5)
```

At `A=N^(6/5+o(1))`, `B,n=N^(3/5+o(1))`, (0.5) has
power `3`, while the Roy determinant gain `nU` has power `39/20`.
Consequently neither Cauchy--Binet, Schur expansion, the compound matrix,
nor the Toda/Hankel recurrence lowers the **uniform** effective order to
`o(nU)`.

High contact at the origin does not repair this by itself.  Whenever
`nu<A(B+1)`, arbitrary leading coefficients of all the `p_j` can be
completed by lower `Z` coefficients so that `ord_0 f=nu`.  Thus exact order
is compatible with the full-support example behind (0.5).

There remains a conditional positive route.  For the **actual** Roy
polynomial, compute the right side of (0.3), after deleting zero modes and
using the actual `m_j`.  If one can prove

```text
sum_s(Delta_s+1)=o(nU)                                (0.6)
```

and control the corresponding nonzero finite Pluecker label, then a
Turan--Nazarov step has the right power budget.  No present Roy selection
theorem proves (0.6).  Exact order alone proves the opposite kind of fact,

```text
M_ext(P,n) >= ord_0 W_n(f)+1
            =n(nu-n+1)+1,                             (0.7)
```

which is close to the critical scale, not an upper bound.

```text
EXACT EXTERIOR WEIGHT/JORDAN FORMULA:             PROVED
GENERIC SHARPNESS FOR A FIXED DEGREE PROFILE:      PROVED
DETERMINANT-SPECIFIC UNIFORM ORDER ON ACTIVE BOX:  STILL N^(3+o(1))
EXACT-ORDER CONTACT FORCES SPECTRAL SPARSITY:      FALSE
TOTAL POSITIVITY FOR THE ACTUAL ROY PACKET:        NOT AVAILABLE
TODA/ORTHOGONAL-POLYNOMIAL RECURRENCE NORMING:     NOT AVAILABLE
ACTUAL-PROFILE CONDITIONAL TEST (0.6):              OPEN AND COMPUTABLE
FINITE A_fin PLUECKER COMPARISON:                  OPEN
SCHANUEL PROVED:                                   FALSE
```

## 1. Exterior-power factorization

Let

```text
V_j=e^(jz) C[z]_(<m_j),       V=direct_sum_j V_j.    (1.1)
```

On `V_j`, differentiation is the Jordan operator

```text
L_j=j I+N_j,       N_j=d/dz.                         (1.2)
```

Let `v` be the coefficient vector of `f`, and let `ell` be evaluation at
zero.  The Hankel determinant is the matrix coefficient

```text
W_n(f)(z)
 =< wedge_(i=0)^(n-1)(ell L^i),
     exp(z L^[n]) wedge_(j=0)^(n-1)(L^j v) >,         (1.3)
```

where `L^[n]` is the induced operator on `wedge^n V`.  Formula (1.3) is
also the Cauchy--Binet expansion of the observation matrix times the
Krylov matrix.  It is important that it is a matrix coefficient of an
exterior representation, not an arbitrary polynomial of bidegree
`(nA,nB)`.

The exterior space splits by occupation profiles:

```text
wedge^n V
 =direct_sum_(|c|=n) tensor_j wedge^(c_j)V_j.         (1.4)
```

The semisimple eigenvalue on the summand indexed by `c` is `wt(c)`.  The
largest nilpotent Jordan block of `N_j` on `wedge^(c_j)V_j` has length

```text
c_j(m_j-c_j)+1.                                      (1.5)
```

One direct proof of (1.5) uses the basis wedges
`e_(q_1) wedge ... wedge e_(q_c)`: the total index can fall from
`sum_(a=0)^(c-1)(m-1-a)` to `sum_(a=0)^(c-1)a`, a difference
`c(m-c)`, and both extreme vectors are connected with a nonzero
coefficient.  Tensoring the blocks adds nilpotent degrees, proving
(0.2)--(0.3).

This formula is sharper than

```text
(nB+1)(nA+1),                                        (1.6)
```

but only by the collision term in the full rectangular degree profile.

## 2. Generic sharpness and the exact profile coefficient

Take independent parameters `a_0,...,a_B` and the top-row packet

```text
P_top(Z,W)=Z^A sum_(j=0)^B a_j W^j.                  (2.1)
```

For a profile `c`, select in the `j`-th Jordan chain the states

```text
Z^A e^(jz), Z^(A-1)e^(jz),...,Z^(A-c_j+1)e^(jz).    (2.2)
```

The corresponding Krylov minor is a confluent Vandermonde times
`prod_j a_j^(c_j)`.  The observation minor is another confluent
Vandermonde.  Their product is nonzero and its `z`-degree is exactly

```text
sum_j [c_j A-c_j(c_j-1)]=delta(c).                  (2.3)
```

Different profiles have different monomials `prod_j a_j^(c_j)`, so they
cannot cancel over `Q(a_0,...,a_B)`.  Hence every feasible profile occurs,
and the degree at a weight `s` is exactly `Delta_s` generically.  This also
proves that a Schur or Pluecker rewriting cannot delete these terms: it
only changes their indexing.

If `n<=B+1`, profiles with `c_j` in `{0,1}` have no collision penalty.
The sums of `n` distinct elements of `{0,...,B}` fill the integer interval

```text
[n(n-1)/2, n(2B-n+1)/2],                             (2.4)
```

containing `n(B-n+1)+1` weights.  This proves (0.5) on taking
`B=2n-1`.  It is a lower bound for the generic determinant subclass, not
merely for the full ambient exponential-polynomial space.

The number of raw Pluecker terms can be as large as

```text
binom(sum_j m_j,n).                                  (2.5)
```

Equal weights reduce (2.5) to at most `nB+1` exponential frequencies.
The long polynomial amplitudes in (0.3), not the raw Pluecker count, are
what retain the supercritical order.

## 3. Exact high contact leaves the top spectrum free

Put

```text
V_low=span{z^q e^(jz):0<=q<A,0<=j<=B},
dim V_low=A(B+1).                                    (3.1)
```

These functions form the standard fundamental basis for

```text
product_(j=0)^B (partial-j)^A.                       (3.2)
```

Therefore their first `A(B+1)` jets at zero form an invertible confluent
Vandermonde matrix.  Given any top part (2.1) and any
`nu<A(B+1)`, choose `g_low` in `V_low` whose first `nu` jets cancel those
of `P_top(z,e^z)` and whose next jet avoids cancellation.  The resulting

```text
f=P_top(z,e^z)+g_low(z)                              (3.3)
```

has exact order `nu`.  For rational `a_j`, the system is rational and one
common denominator makes `P` integral.  Lower `Z` coefficients do not
change the top profile coefficients in Section 2.

On the active schedule

```text
nu=N^(27/20+o(1))/log N,
A(B+1)=N^(9/5+o(1)),                                 (3.4)
```

so the hypothesis of the completion lemma has a large margin.  Exact
contact, even with integral coefficients, therefore supplies no structural
upper bound better than (0.3).  This statement does not assert that the
completion has Roy's final height and uniform-smallness bounds.  Those
additional conditions could force an exceptional degree profile, but no
current theorem says that they do.

There is also a universal lower bound from contact.  The already proved
leading term formula gives

```text
ord_0 W_n(f)=n(nu-n+1).                              (3.5)
```

A nonzero exponential polynomial of minimal constant-coefficient ODE order
`M` cannot vanish to order `M` at one point.  Thus (3.5) proves (0.7).
At `nu~U/log U`, its right side is `nU/log U`: a fixed-ratio Remez exponent
could still be little-oh of `nU`, while any extra `log N` condition-number
loss is already critical.  This explains why an **upper** profile theorem,
not another zero estimate, is the missing input.

## 4. Why positivity and Toda do not close the norming map

For constant positive discrete weights, a Hankel determinant has the
familiar Cauchy--Binet sum of squared Vandermondes.  In the present packet:

1. polynomial amplitudes are confluent (derivatives of point masses);
2. Roy cancellation gives signed integral coefficients;
3. the desired finite coordinate is a prescribed filtered `A_fin` minor,
   not the sum of all positive principal minors.

Already for `n=2`, four modes have a weight-three top coefficient

```text
9 a_0 a_3+a_1 a_2.                                  (4.1)
```

The integral choice `(a_0,a_1,a_2,a_3)=(9,9,9,-1)` makes (4.1) zero.
Thus no total-positivity conclusion is available without a new sign theorem
for the actual Roy polynomial.

Hankel determinants are tau functions and obey Jacobi/Toda identities.
For example, adjacent determinants satisfy a bilinear relation of the form

```text
W_n W_n''-(W_n')^2=W_(n-1)W_(n+1).                  (4.2)
```

Such identities organize the same Pluecker coordinates but do not bound a
prescribed coordinate from one small matrix coefficient.  Orthogonal-
polynomial three-term recurrences additionally require quasi-definiteness;
their coefficients divide by adjacent Hankel determinants, which may vanish
in this signed packet.  The Hankel/tau interpretation is described, for
example, by
[Kajiwara--Mazzocco--Ohta](https://arxiv.org/abs/nlin/0701029).
It provides no coefficient-to-curve norming theorem of the required type.

## 5. Exact remaining target

The exterior calculation replaces the vague determinant-specific target by
a checkable dichotomy.

```text
ActualRoyExteriorProfile:
  for the selected P_N, compute m_j=deg p_j+1 and the active profiles;
  prove either

    sum_s(1+max_(wt(c)=s) sum_j c_j(m_j-c_j))=o(nU),

  or a stronger norming estimate which uses the decomposable Krylov
  Grassmannian and has o(nU) logarithmic condition number;
  identify the surviving coefficient with the same labelled A_fin line.
                                                               (5.1)
```

The first branch is now finite and algorithmic.  The second must use more
than Cauchy--Binet, Schur functions, total positivity, or Toda recurrence,
because Sections 2--3 give full-complexity exact-contact members of the
same determinant class.

## 6. Reproduction

Run

```powershell
python computations/check_t4_hankel_wronskian_exterior_spectrum_norming.py
```

The checker verifies the profile-degree formula symbolically, computes the
exact exterior ODE bound by dynamic programming, checks the active exponent
obstruction, constructs an exact high-contact rational/integral completion
with unchanged top spectrum, and verifies the signed cancellation (4.1).
