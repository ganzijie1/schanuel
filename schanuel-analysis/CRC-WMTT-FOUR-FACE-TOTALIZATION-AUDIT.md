# WMTT four-face same-object totalization audit

Date: 2026-11-25

## 1. Verdict

For the single non-coordinate WMTT relation

```text
p=(V-U^2),              wt(U,V)=(1,2),
```

the finite four-face translation prototype, the relation factor, the
constant augmentation, evaluation at `(U,V)=(2,4)`, the Roy columns, the
Smith charge, and the prototype Gram quotient can all be placed in **one
literal based integral complex** and **one literal endpoint matrix**.

The exact checker proves on this object:

```text
signed total differential squares to zero;
the total complex has an integral contraction;
all nonzero Smith factors of its differentials are one;
SL-4 relation/face labels are internally compatible on the complete object;
SL-5 holds on the complete finite object;
the oriented constant generator is represented by an explicit source vector;
SL-6 ends in the explicit but trivial consumer Z/1Z;
CRC-6 column identification holds;
CRC-7 prototype Gram bookkeeping uses the same endpoint matrix.
```

The last two statements do not supply Roy smallness or the actual T2 metric.
The construction is neither an arbitrary-prime theorem nor a full Gate I
certificate.

## 2. Completing the four faces before totalization

The truncated translation window has

```text
K_1^win = Z^8,        K_0=Z^9,
```

where `K_0` consists of one constant and two `2 x 2` translation channels.
The truncated differential has four missing degree-zero coordinates and four
zero degree-one columns.  They are exactly

```text
lower multiplier: 2,       upper multiplier: 2,
lower jet:        2,       upper jet:        2.
```

Introduce one degree-one generator for each lower face and one degree-two
generator for each upper face.  This gives

```text
K_2=Z^4 --d_K,2--> K_1=Z^12 --d_K,1--> K_0=Z^9.    (2.1)
```

Here `d_K,1` is the truncated translation differential followed by the four
lower-face inclusions; `d_K,2` includes the four upper generators into the
four zero columns.  Direct integer calculation gives

```text
d_K,1 d_K,2=0,
rank(d_K,1)=8,       rank(d_K,2)=4,
H_0(K)=Z*1,          H_i(K)=0 for i>0.               (2.2)
```

There are integral maps `h_K,0`, `h_K,1` and the constant projection `pi_K`
with

```text
d_K,1 h_K,0+pi_K=1,
h_K,0 d_K,1+d_K,2 h_K,1=1,
h_K,1 d_K,2=1.                                     (2.3)
```

Thus the four named faces are no longer separate diagnostics: they are cells
of one split based complex.

## 3. The WMTT relation factor and signed total complex

On the ambient monomial window

```text
P=Z<1,U,V,U^2,UV,V^2,U^2V,UV^2,V^3>=Z^9,
```

normal form modulo `V-U^2` gives `rho:P->R=Z<1,U,...,U^6>=Z^7`.
The relation module `L=Z^2` has columns

```text
g=V-U^2,              Vg=V^2-U^2V.                  (3.1)
```

There is a coordinate section `sigma:R->P` such that

```text
[sigma | d_rel] in GL_9(Z),
rho sigma=1,          rho d_rel=0.                   (3.2)
```

Totalize (2.1) with `L -> P`, using

```text
d(x tensor y)=d_K x tensor y+(-1)^deg(x)x tensor d_rel y.
```

The resulting based complex is

```text
T_3=Z^8 -> T_2=Z^60 -> T_1=Z^126 -> T_0=Z^81.       (3.3)
```

The checker verifies both signed square-zero identities.  Its differential
ranks are `8,52,74`, so

```text
H_0(T)=R=Z^7,        H_i(T)=0 for i>0.               (3.4)
```

All nonzero Smith factors of all three total differentials are one.  More
strongly, totalizing (2.3) with the split relation contraction gives explicit
integer homotopies `H_0,H_1,H_2` satisfying

```text
d_1 H_0+Pi=1,
H_0 d_1+d_2 H_1=1,
H_1 d_2+d_3 H_2=1,
H_2 d_3=1.                                          (3.5)
```

This proves `SL-5` on the complete finite prototype, not merely on the
relation factor.  It also proves the internal part of `SL-4`: the same
relation labels and signed arrows occur on every face cell in the single
totalized object.  But `SL-4` additionally quantifies over two adjacent
windows and requires their common bulk to be literally identical.  Since
this construction contains only one window, that adjacent-window clause is
not proved.  It remains open for the actual all-parameter Roy faces.

## 4. One endpoint matrix, augmentation, and snake consumer

Let `Phi_free:Z^8->P` be the same finite Roy/Macaulay matrix used in the
earlier WMTT certificate.  Lift its columns into the constant `K_0`
coordinate and adjoin the total boundary:

```text
Phi_tot=[d_1 | (1_K tensor Phi_free)] : Z^134 -> Z^81.       (4.1)
```

Reduction by the same quotient map, not by a separately chosen isomorphism,
gives

```text
(pi_K tensor rho) Phi_tot=[0 | rho Phi_free].        (4.2)
```

Evaluation is the single row

```text
epsilon=(constant-coordinate on K_0) tensor
        (monomial evaluation at (2,4)).              (4.3)
```

It satisfies

```text
epsilon d_1=0,
epsilon(1)=1,
epsilon Phi_tot=(evaluation of the displayed Roy columns).  (4.4)
```

The checker constructs an explicit integral source vector `c_tot` containing
both Roy coefficients and the required relation-boundary correction, with

```text
Phi_tot c_tot=1,       epsilon Phi_tot c_tot=1.       (4.5)
```

Deleting the constant row from (4.1) gives `B_tot`.  Exact Smith arithmetic
returns

```text
Delta_80(B_tot)=1584,
Delta_81(Phi_tot)=1584,
a=Delta_81/Delta_80=1.                              (4.6)
```

Hence the prototype snake endpoint is explicitly

```text
Z --1--> Z -> Z/1Z,
n |-> n,       n |-> n mod 1.                       (4.7)
```

Thus `SL-6` commutes and closes on this instance, but only in its degenerate
unit-modulus case.  It tests no nontrivial `S`-primary valuation and does not
establish the general `Z/a_N Z` consumer required by BIR-7.

## 5. Same-matrix Gram and the exact CRC boundary

Using the rows of the same matrix (4.1), with no replacement of the quotient,
the checker obtains

```text
covol(Q)^2
 =a^2 det(B_tot B_tot^T)/det(Phi_tot Phi_tot^T)
 =204333790/8537801417.                              (5.1)
```

This improves the earlier interface audit in one precise sense: the signed
four faces and relation factor are now genuinely present in the matrix whose
Smith and Gram data are computed.  The status split is nevertheless:

```text
CRC-6a  evaluation equals the displayed column values       PROVED;
CRC-6b  all-parameter Roy smallness on those columns         OPEN;

CRC-7a  one Smith charge on the totalized endpoint           PROVED;
CRC-7b  one prototype Euclidean Gram on that same matrix     PROVED;
CRC-7c  comparison with the actual weighted T2 Gram          OPEN;
CRC-7d  subcritical uniform distortion for all A,B,N         OPEN.
```

The actual T2 endpoint audit also shows that the true mode-color state is
45-dimensional and is not represented by these two translation channels.
Consequently (5.1) cannot be promoted to the global T2 estimate.

## 6. Exact scope

The proved statement is exactly:

```text
one WMTT prime p=(V-U^2);
one finite monomial window;
one finite two-channel four-face model;
one unit relation divisor;
one trivial snake modulus a=1;
one prototype Euclidean metric.
```

It does not prove:

1. `SL-3` for an arbitrary prime or for the full Roy operator;
2. the adjacent-window clause of `SL-4`, and complete-object `SL-4/5` for the
   real multiplier/jet/mode-color endpoint;
3. nontrivial `SL-6` with an `S`-primary cyclic obstruction;
4. Roy smallness for the columns of (4.1) in an asymptotic family;
5. a subcritical comparison from (5.1) to the actual T2 metric;
6. Gate I or Schanuel's conjecture.

## 7. Checker

Run

```text
python computations/crc_wmtt_four_face_totalization.py
```

The checker uses exact integer/rational arithmetic.  It explicitly reports
the open CRC-6/7 fields and `gate_i_closed=False`.
