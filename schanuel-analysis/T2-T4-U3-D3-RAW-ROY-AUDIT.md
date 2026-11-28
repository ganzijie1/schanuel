# T2--T4 `U=3` versus raw `D_3` Roy rows audit

Date: 2026-11-28

## 0. Verdict

The relation-free formula in
`T2-T4-RELATION-FREE-SPENCER-BRIDGE.md` has an exact specialization at
`U=3`, but it must be stated with the correct source coefficients.  If

```text
D_u=partial_X+uY partial_Y,
P_c(X,Y)=sum_(m,k)c_(m,k)X^kY^m,
```

then

```text
ev_u F_pure(b)
 = (D_u^r P_(ev_u b)(j,2^j))_(j,r),                 (0.1)
P_(ev_u b)=sum_(m,k)b_(m,k)(u)X^kY^m.               (0.2)
```

Thus `U=3` is literally a packet of raw `D_3` rows of the specialized
polynomial `P_(ev_3 b)`.  It is a packet of raw `D_3` rows of the *original*
auxiliary polynomial `P_a` only if the specialized source coefficients agree
with `a`, or, for an incomplete finite sampling packet, agree modulo the
kernel of that packet.  The bridge does not prove this agreement.

Moreover, raw powers of the two directions

```text
D=partial_X+Y partial_Y,       D_3=partial_X+3Y partial_Y
```

do not supply the mixed two-direction jet rectangle.  Already at order two,
`D^2` and `D_3^2` give only two linear combinations of three mixed jets.
If all mixed compositions `D^a D_3^b` are supplied, the two directions do
generate the full two-variable differential algebra over `Q`, but not by a
unimodular integral change of basis.  This is a stronger analytic supplier
than two separate families of pure raw rows.

```text
U3_PURE_FOLD_IS_RAW_D3_OF_SPECIALIZED_POLYNOMIAL: TRUE
B_MK_AT_3_ARE_AUTOMATICALLY_ORIGINAL_COEFFICIENTS: FALSE
PURE_D_AND_D3_POWERS_GIVE_FULL_MIXED_JETS: FALSE
MIXED_D_D3_COMPOSITIONS_GIVE_FULL_JETS_OVER_Q: TRUE
MIXED_CHANGE_OF_BASIS_IS_UNIMODULAR_OVER_Z: FALSE
EXISTING_RAW_D_SUPPLIER_AUTOMATICALLY_SUPPLIES_D3: FALSE
SCHANUEL_PROVED: FALSE
```

## 1. The exact specialization theorem

Let `e_(m,k)=X^kY^m`.  Formula (6) of the Spencer bridge says

```text
p_(m,k)(U)[j,r]
 =D_U^r e_(m,k)(j,2^j).                              (1.1)
```

For a finite family `b_(m,k)(U) in Z[U]`, linearity and evaluation at an
integer `u` give

```text
ev_u(sum_(m,k)b_(m,k)(U)p_(m,k)(U))[j,r]
 =sum_(m,k)b_(m,k)(u)D_u^r e_(m,k)(j,2^j)
 =D_u^r P_(ev_u b)(j,2^j).                           (1.2)
```

No analytic estimate is used in (1.2); it is an exact algebraic identity.
In particular, evaluation at `U=3` can be *implemented* by raw `D_3` rows
provided that the polynomial on which those rows act is declared to be
`P_(ev_3 b)`.

Now let the Roy construction have selected

```text
P_a=sum_(m,k)a_(m,k)X^kY^m.                          (1.3)
```

On a selected finite packet `S`, (1.2) equals the `D_3` packet of `P_a` iff

```text
R_(3,S)(ev_3 b-a)=0,                                 (1.4)
```

where `R_(3,S)` is the finite `D_3` sampling matrix.  If `R_(3,S)` is
injective on the stated coefficient box, (1.4) is equivalent to

```text
b_(m,k)(3)=a_(m,k) for every (m,k).                   (1.5)
```

Without injectivity, equality modulo `ker R_(3,S)` is enough for those rows,
but this weaker equality does not canonically identify the two coefficient
lattices or transfer height bounds.

The constant-multiplier case is the clean same-object case:

```text
b_(m,k)(U)=a_(m,k)  for every (m,k).                  (1.6)
```

Then (1.2) at `u=3` is exactly the raw `D_3` packet of the original
polynomial.  General polynomial multipliers do not satisfy (1.6).

## 2. What `b_(m,k)(3)` means

Writing

```text
b_(m,k)(U)=sum_s b_(m,k,s)U^s
```

gives

```text
b_(m,k)(3)=sum_s 3^s b_(m,k,s).                      (2.1)
```

These are evaluations of the **source multiplier polynomials** in the
coefficient--Toeplitz fold.  They are not, by definition, the coefficients
`a_(m,k)` of the Roy auxiliary polynomial.  An equality between (2.1) and
`a_(m,k)` needs a separately declared source map or the explicit condition
(1.5).

The distinction is even sharper after the Spencer source automorphism.  If
`E_U=U partial_U`, formula (12) of the bridge gives

```text
(Theta_X b)_(m,l)(3)
 =sum_(k>=l)(-1)^(k-l)binom(k,l)
              (E_U^(k-l)b_(m,k))(3).                 (2.2)
```

For one term `cU^s` in `b_(m,k)`, its contribution to (2.2) is

```text
c(-1)^(k-l)binom(k,l)s^(k-l)3^s.                    (2.3)
```

Thus the `D_3` polynomial after `Theta_X` has transformed evaluated source
coefficients.  Unitriangularity of `Theta_X` over the multiplier lattice
does not identify those coefficients with the independently selected Roy
coefficient vector.

## 3. Why two pure directions are insufficient

Put

```text
N=partial_X,       E=Y partial_Y,
D=N+E,             D_3=N+3E.                         (3.1)
```

The operators `N,E` commute.  At homogeneous differential order `q`, the
mixed symbols

```text
N^(q-i)E^i,        0<=i<=q,                          (3.2)
```

span a space of dimension `q+1`.  The two pure rows `D^q,D_3^q` span at
most a two-dimensional subspace.  For `q>=2` they cannot recover (3.2) by an
order-preserving universal linear transformation.

There is a concrete integral second-order witness.  At `(X,Y)=(0,1)`, let

```text
Q=3X^2-4X(Y-1)+(Y-1)^2.                              (3.3)
```

Then

```text
Q=DQ=D_3Q=D^2Q=D_3^2Q=0,
E^2Q=2                                                   (at (0,1)). (3.4)
```

Indeed the second mixed jet is

```text
(N^2Q,NEQ,E^2Q)=(6,-4,2),                            (3.5)
```

which is orthogonal to both coefficient vectors `(1,2,1)` and `(1,6,9)`.
Consequently even all pure rows through depth two fail to determine the
second transverse jet.

This is a finite order statement.  It does not claim that an arbitrarily
large complete sampling family cannot eventually be injective on a fixed
finite polynomial box.  It proves the narrower fact needed here: two pure
direction families are not the rectangular mixed-jet supplier used by a
two-direction coefficient extractor.

## 4. What becomes sufficient if mixed compositions are allowed

The first-order change of variables is invertible over `Q`:

```text
N=(3D-D_3)/2,       E=(D_3-D)/2.                     (4.1)
```

Therefore, for every `q`, the `q+1` mixed operators

```text
D^(q-i)D_3^i,       0<=i<=q,                         (4.2)
```

form a basis of the order-`q` mixed symbols over `Q`.  They are enough to
recover every operator in (3.2).  But the determinant of the induced
change on the `q`th symmetric power is, up to sign,

```text
2^(q(q+1)/2).                                         (4.3)
```

Hence this is not an integral unimodular replacement.  Formula (4.1) also
shows directly that a recovered order-`q` operator may require a denominator
dividing `2^q`.  Any use in the product formula must record the resulting
`2`-primary index or clear it explicitly.

Most importantly, supplying only

```text
(D^rP)_r       and       (D_3^rP)_r                  (4.4)
```

does not supply (4.2).  The cross rows `D^aD_3^bP`, with both `a,b>0`, are
additional analytic data.

## 5. Analytic and same-object gap

The declared Waldschmidt--Roy rows in the current assembly use

```text
D=partial_X+Y partial_Y
```

on the selected auxiliary polynomial.  Algebraically,

```text
D_3^r=(D+2E)^r
     =sum_(i=0)^r binom(r,i)2^i E^iD^(r-i).           (5.1)
```

Thus a smallness estimate for the pure `D` rows does not imply one for
`D_3` without transverse `E` control or a new comparison theorem.  Replacing
`P_a` by `P_(ev_3 b)` creates a second gap: its coefficient height and its
Roy smallness are not inherited merely from identity (1.2).

Accordingly, a valid `D_3` route still needs a same-object supplier with all
of the following fields:

```text
1. the polynomial acted on is the selected P_a, or a proved bounded image;
2. b_(m,k)(3)=a_(m,k), or equality modulo a proved adequate sampling kernel;
3. raw D_3 smallness on the required node--jet window;
4. if mixed extraction is used, smallness for every required D^aD_3^b row;
5. the 2-primary lattice cost from (4.1)--(4.3).
```

None of these analytic conclusions follows from evaluation at `U=3` alone.

## 6. Reproduction

Run

```text
python computations/check_t2_t4_u3_d3_raw_roy.py
```

The checker verifies (1.2) on exact symbolic finite examples, the evaluated
`Theta_X` weights (2.3), the counterexample (3.3)--(3.5), and the symmetric
power ranks and determinants in (4.3).

