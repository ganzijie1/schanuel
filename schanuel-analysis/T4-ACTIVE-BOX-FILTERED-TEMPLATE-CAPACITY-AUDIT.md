# Active-box filtered-template capacity audit

Date: 2026-11-28

## 0. Verdict

The uniform family `Q_r=Z^rP_dagger` proves that marked templates exist at
every abstract origin depth, but it does not fit the active Roy coefficient
box at the required depth.

Use the active exponents

```text
A_N=N^(6/5+o(1)),    B_N=N^(3/5+o(1)),
T_N=N^(27/20-o(1)).
```

To obtain origin order at least `T_N`, the family `Q_r` needs
`r>=T_N-6`, hence

```text
deg_Z Q_r=r+3>=T_N-3>A_N
```

for all sufficiently large `N`.  Therefore neither `Q_r` nor its primitive
rank-six block `Z^rK_3` belongs to the active coefficient lattice.

This is not only a defect of that formula.  A nonzero exponential polynomial

```text
F(z)=sum_(j=0)^b p_j(z) exp(jz),     deg p_j<=A,
```

has origin order at most

```text
(A+1)(b+1)-1.                                      (0.1)
```

The bound follows from the nonsingularity of the confluent Vandermonde
matrix for the distinct frequencies `0,...,b`.  Consequently every active
template of depth `T_N` must have

```text
b >= ceil((T_N+1)/(A_N+1))-1
  =N^(3/20+o(1)).                                   (0.2)
```

The required `W` growth is compatible with `B_N=N^(3/5+o(1))`.  Thus the
capacity ledger leaves a substantial interval

```text
N^(3/20+o(1)) <= b <= N^(3/5+o(1)).                 (0.3)
```

The correct next template is a growing-`W` Hermite--Pade element in the
exact origin kernel, equipped with a stable relative Smith mark.  A
fixed-`W` multiplication of `P_dagger` cannot be the production family.

```text
ABSTRACT_QR_MARKED_TEMPLATE_ALL_DEPTHS:              PROVED
QR_FITS_ACTIVE_ROY_BOX_AT_DEPTH_TN:                  FALSE
FIXED_W_DEGREE_TWO_CAN_REACH_ACTIVE_DEPTH:           FALSE
CONFLUENT_ORDER_CAPACITY:                            (A+1)(b+1)-1
MINIMUM_ACTIVE_W_DEGREE_EXPONENT:                    3/20
ACTIVE_W_DEGREE_ALLOWANCE_EXPONENT:                  3/5
GROWING_W_HERMITE_PADE_CAPACITY_AVAILABLE:           TRUE
GROWING_W_STABLE_RELATIVE_SMITH_MARK:                OPEN
GROWING_W_ROY_SMALL_METRIC_OWNER:                    OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Confluent order bound

The coefficient space has dimension `D=(A+1)(b+1)`.  Its first `D` origin
jets form the square confluent exponential Vandermonde matrix

```text
O[k;(i,j)]=(k)_i j^(k-i),       0<=k<D.
```

Its determinant is nonzero because the functions
`z^i exp(jz)`, `0<=i<=A`, `0<=j<=b`, are a fundamental family for the
constant-coefficient differential equation

```text
prod_(j=0)^b (d/dz-j)^(A+1) F=0.
```

Initial values of orders `0,...,D-1` determine a solution uniquely.  Hence
vanishing of all `D` jets forces `F=0`, proving (0.1).  The Hermite-residue
basis shows sharpness: its terminal element has leading term
`z^(D-1)/(D-1)!`.

## 2. Active exponent comparison

The ratio of required depth to one `Z` block is

```text
T_N/(A_N+1)=N^(27/20-6/5+o(1))=N^(3/20+o(1)).
```

Thus bounded `b` is impossible, while the allowed `B_N` has excess exponent
`3/5-3/20=9/20`.  The growing-`W` redesign does not consume the full
coefficient dimension:

```text
(A_N+1)(b+1)=N^(27/20+o(1))
```

at the minimal capacity threshold, compared with the complete active
dimension `N^(9/5+o(1))`.

Capacity alone says nothing about integral denominator height, the mod-16
Smith cylinder, non-origin halo, or target-coset selection.  These are the
remaining requirements.

## 3. Reproduction

Run

```powershell
python computations/check_t4_active_box_filtered_template_capacity.py
```

The checker verifies exact confluent ranks in bounded windows, the sharp
Hermite-residue leading order, and all rational exponent comparisons.
