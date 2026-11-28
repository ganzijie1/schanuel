# T4 six-term Kummer tensor collar-period audit

Date: 2026-11-27

## 0. Verdict

Put `L=log(3)` for a chosen branch and `tau=2*pi*i`.  In compatible
rational Betti and de Rham bases, use the Kummer comparison matrix

```text
P_3(L)=[[1,L],[0,tau]].                                (0.1)
```

For every `q(V)=sum_(j=0)^A q_j V^j` in `Z[V]`, there is an entirely
rational pair of vectors in the finite tensor object

```text
U_A=direct_sum_(j=0)^A M(3)^(tensor j)                 (0.2)
```

whose Betti--de Rham matrix coefficient is exactly `q(L)`.  Tensoring this
pair `H` times gives the coefficient `q(L)^H`.  Multiplication by the
rational collar constant

```text
C_H=det(G_Rees) product_(j=0)^(H-1) j!
```

therefore realizes the actual collar Wronskian

```text
C_H q(L)^H                                             (0.3)
```

as a concrete rational **mixed Kummer period matrix coefficient**.  This
repairs the earlier statement that a Kummer owner was merely desirable: at
the single complex place and for a fixed polynomial, the owner and the
rational matrix-coefficient pair are explicit.

It does not give a rational section of the pure eta Tate determinant line.
The entry `L` is an off-diagonal extension period.  Passing to `Gr^W`, or
to any fixed pure Tate quotient, replaces (0.1) by

```text
P_gr=diag(1,tau),                                      (0.4)
```

and kills every selected `L^j` path with `j>0`.  The direct pure quotient
of the construction below retains only `q_0`; the `j`-th unipotent
associated-graded symbol retains the coefficient `q_j` in one weight, not
the numerical sum `q(L)`.  More generally a morphism to one fixed Tate line
has period `c tau^r`, `c in Q`, and is independent of the Kummer extension
coordinate.  Hence no functorial pure-Tate projection can equal (0.3) for
all branches when `q` is nonconstant.

The exact remaining object is consequently a **mixed**, branch-framed,
adelic Kummer-to-eta comparison.  Taking the determinant or the pure Tate
graded of `M(3)` cannot perform the required evaluation.

```text
Q_LOG3_MIXED_KUMMER_MATRIX_COEFFICIENT:       CONSTRUCTED
Q_POWER_H_SAME_MIXED_OWNER:                   CONSTRUCTED_BY_TENSOR_POWER
COLLAR_WRONSKIAN_COMPLEX_PERIOD:              CONSTRUCTED
ORDINARY_TRANSLATION_JETS:                    EXPLICIT
BRANCH_TRANSLATION:                           L_TO_L_PLUS_N_TAU
PURE_TATE_PROJECTION_RETAINS_FULL_VALUE:      FALSE
DIRECT_GRADED_PROJECTION_RETAINS:             q_0
UNIPOTENT_DEGREE_J_SYMBOL_RETAINS:            q_j_NOT_q(L)
RATIONAL_SECTION_OF_ETA_TATE_LINE:            NOT_CONSTRUCTED
MIXED_ADELIC_COMPARISON:                      OPEN
SCHANUEL_PROVED:                              FALSE
```

## 1. Concrete rational matrix coefficient

Let `a_j` select the all-zero Betti row of `P_3^(tensor j)` and let `v_j`
select its all-one de Rham column.  Both selectors are rational and

```text
a_j P_3(L)^(tensor j) v_j=L^j.                        (1.1)
```

For `j=0`, the tensor unit gives `1`.  On the direct sum (0.2), set

```text
a_q=direct_sum_(j=0)^A q_j a_j,
v_A=direct_sum_(j=0)^A v_j.
```

Then

```text
a_q P_U v_A=sum q_j L^j=q(L).                         (1.2)
```

This is a genuine period matrix coefficient between rational realization
vectors.  It is not a rational number and it is not a morphism
`U_A -> Q(0)`: matrix coefficients of a mixed comparison are not morphisms
of mixed Hodge structures.

Taking `(a_q,v_A)^(tensor H)` yields `q(L)^H`.  Equivalently, expanding the
tensor gives the integer coefficients of `q(V)^H` in tensor degrees at most
`AH`.  Thus no new transcendental scalar is inserted in order to form the
power.  If the fixed Rees presentation is integral, `C_H` is integral; after
the already declared localization it is rational.  Scaling the rational
Betti selector by `C_H` proves (0.3).

This construction is polynomial-dependent.  It does not make the infinite
ring `Q[V]` a finite Kummer object uniformly in all degrees.  The Roy bound
`A` supplies the finite tensor cutoff.

## 2. Ordinary jets and the collar determinant

Use the universal extension coordinate `V` before evaluation.  Translation
by an additive parameter gives

```text
q(V+t)=sum_(k=0)^A q^(k)(V)t^k/k!.                    (2.1)
```

The ordinary jet is `q^(k)(L)`, while coefficient extraction in `t` is the
divided jet `q^(k)(L)/k!`.  These are again mixed Kummer matrix coefficients:
replace `q` in (1.2) by the rational polynomial `q^(k)`.

For the same-column flag `x^j q(x)`, `0<=j<H`, the ordinary Wronskian is

```text
det((d/dx)^i[x^j q(x)])_(0<=i,j<H)
  =(product_(j=0)^(H-1) j!) q(x)^H.                  (2.2)
```

Evaluating `x=L` and multiplying by `det(G_Rees)` is exactly (0.3).
Consequently the ordinary jets, factorial index, `q^H`, and collar Gram all
live in one finite mixed Kummer tensor construction at the complex place.

## 3. Branch translation

Changing the logarithm branch by `n in Z` gives

```text
L -> L+n tau,
P_3(L+n tau)=[[1,n],[0,1]] P_3(L).                   (3.1)
```

The left matrix is integral and its tensor powers give the monodromy action
on every summand of `U_A`.  The same rational selectors therefore read

```text
q(L) -> q(L+n tau),
C_H q(L)^H -> C_H q(L+n tau)^H.                      (3.2)
```

For `F(V)=q(V)^H`, the ordinary branch-translation jets are

```text
(d/dn)^k F(L+n tau)|_(n=0)=tau^k F^(k)(L).           (3.3)
```

They should not be confused with the Roy analytic orbit
`(Z,W)=(L+t,3 exp(t))`: (3.3) tracks deck translation of the Kummer
extension only.  The earlier Roy--Rees identity supplies the additional
`W partial_W` direction before the residual polynomial `q(V,3)` is formed.

## 4. Weight and unipotent filtrations

The Kummer object is an extension

```text
0 -> Q(1) -> M(3) -> Q(0) -> 0.                      (4.1)
```

Its associated-graded comparison is (0.4).  Tensor powers have pure pieces
`Q(r)`, with comparison period `tau^r`.  The path producing `L^j` in (1.1)
crosses the extension off-diagonal in every tensor factor.  It disappears
after applying `Gr^W`.

There is a second useful bookkeeping filtration: scale the extension entry
by a formal `z`.  Then

```text
q(zL)=sum_(j=0)^A q_j z^j L^j.                       (4.2)
```

The degree-`j` symbol extracts `q_j L^j`; after pure Tate normalization its
rational datum is the single coefficient `q_j` (with the appropriate fixed
power of `tau`).  No graded piece contains the sum over all `j`.  The
numerical value is created only by the mixed comparison matrix before
grading.

This proves the functorial no-go without assuming algebraic independence of
`log 3` and `pi`.  A pure Tate quotient is insensitive to the extension
class and to (3.1), whereas a nonconstant `q(L+n tau)^H` is not.  Therefore
the two cannot agree as a branch-compatible construction.  At one fixed
branch, excluding an accidental equality with `c tau^r` for every possible
`q,r` would require transcendence information not presently available; no
such stronger numerical claim is used.

## 5. Exact gain and remaining gate

The construction closes three formerly separate complex-place types:

1. `q(log 3)` is not an illegal specialization to `Q`; it is a legal mixed
   Kummer period matrix coefficient.
2. Its `H`-th power and the collar Wronskian use rational tensor operations
   and the same polynomial-dependent finite owner.
3. Branch changes and ordinary jets are explicit unipotent actions and
   rational derived matrix coefficients.

It does not close the eta attachment.  A valid next record must map this
mixed Kummer tensor object, with its branch frame and all finite-place
realizations, to the complete mixed eta/Rees determinant object before
taking `Gr^W` or determinants.  Such a map must reproduce (0.3) at infinity
and compatible integral norms at every finite place.  The pure Tate line
alone cannot remember the extension coordinate.

## 6. Reproduction

Run

```text
python computations/check_t4_sixterm_kummer_tensor_collar_period.py
```

The checker verifies the Kronecker matrix coefficients, tensor-power
realization of `q^H`, monodromy translation, ordinary translation jets,
Wronskian identity, and loss of off-diagonal extension periods on `Gr^W`.

