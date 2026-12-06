# Conditional one-center surplus at maximal fibre scale

## 1. One-center auxiliary scale

Assume `m>=2` and, conditionally, choose

```text
T=epsilon L^(m+1),       epsilon>0 fixed.       (1.1)
```

Let `P` be an algebraic-coefficient source polynomial in the box `A_L`,
normalized by

```text
P(o)=1,       o=(0,1),                          (1.2)
```

and suppose its radial jets vanish on `W` through order `T-1`.  Then

```text
f(t)=P(tc,exp(tc))                              (1.3)
```

has a zero of order at least `T` at `t=1` and `f(0)=1`.

## 2. Growth bound

Put

```text
C_c=sum_i |c_i|.                                (2.1)
```

The exponential type of (1.3) is at most

```text
tau_L=C_c L.                                    (2.2)
```

The additive polynomial degree is at most `mL`.  Hence on `|t|=R`,

```text
log ||f||_R
 <=h(P)+O_m(L log(R+1))+tau_L R+O_m(L).         (2.3)
```

All constants depending on the fixed point `c` are absorbed in the
`O_c` notation below.

## 3. Optimized one-zero disk estimate

The one-center case of note 42 gives

```text
0=log|f(0)|
 <=log||f||_R-T log R.                          (3.1)
```

Choose

```text
R=T/tau_L.                                      (3.2)
```

For large `L`, this is greater than one.  Substitution gives

```text
0<=h(P)+O_c(L log L)+T-T log(T/tau_L).         (3.3)
```

Since

```text
log(T/tau_L)=m log L+O_(c,epsilon)(1),          (3.4)
```

we obtain:

### THEOREM 3.1 -- CONDITIONAL ONE-CENTER CONTRADICTION THRESHOLD

If there is a fixed `delta>0` such that

```text
h(P)<=(m-delta)T log L+O(T),                    (3.5)
```

then (3.3) is impossible for all sufficiently large `L`.

The polynomial-amplitude term `O(L log L)` is negligible because
`T asymp L^(m+1)` and `m>=2`.

## 4. Global-scale correction

The generic radial rank capacity from note 175 is

```text
R_L=(2L+1)^m(mL+1) asymp 2^m m L^(m+1).        (4.1)
```

It does not follow that one may choose this `T` while retaining a global
kernel with constant algebraic coefficients.  If

```text
a=dim closure(pi_x(W)),                          (4.2)
```

then the global multigraded Hilbert balance of note 175 gives instead

```text
T_global asymp L^(1+m/(a+1)).                  (4.3)
```

At this scale the optimized one-center logarithmic coefficient is

```text
log(T_global/L)
 =(m/(a+1))log L+O(1).                          (4.4)
```

In the worst case `a=m-1`, the coefficient is only one.  This is the
critical equality encountered in the rank-two terminal problem.  Hence a
single center removes the multicenter complications only in strata where
the sharp global height constant is strictly below `m/(a+1)`; it is not a
uniform replacement for the multicenter construction.

## 5. The two remaining constants

To invoke Theorem 3.1 one needs:

### TARGET CONDITIONAL ONE-CENTER POINTED SIEGEL

For a stratum of additive projection dimension `a`, construct at its actual
scale (4.3)

```text
P in A_L,
P(o)=1,
R^q P|_W=0 for 0<=q<T,                         (5.1)
```

with a fixed kernel margin and

```text
h(P)<=(m/(a+1)-delta)T log L+O(T).              (5.2)
```

This target has two logically separate parts:

1. **pointed consistency:** the affine slice `P(o)=1` meets the global
   algebraic-coefficient kernel;
2. **sharp slope constant:** the absolute Siegel bound, including quotient
   lattices and factorial normalization, has leading coefficient strictly
   below `m`.

The affine generic Wronskian and determinant slopes are controlled by notes
175--176, but generic function-field kernels do not automatically descend
to constant algebraic source coefficients.  Therefore those notes do not
by themselves prove pointed consistency.

## 6. Identity stratum

If `o in W`, condition `P(o)=1` is impossible.  The leading-coefficient
disk theorem of note 164 still supplies the same `mT log L` analytic gain,
with an additional favorable `-S log R` term.  The unresolved issue there
is arithmetic descent of the radial leading coefficient, not the analytic
constant.

Thus the conditional one-center route still leaves the two anchor branches
and, in the dominant-additive stratum, the critical height equality:

```text
o notin W: pointed global-kernel consistency;
o in W:    radial-coefficient descent.          (6.1)
```
