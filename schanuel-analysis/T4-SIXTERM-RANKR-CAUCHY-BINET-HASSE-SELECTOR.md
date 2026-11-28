# T4 six-term rank-r Cauchy--Binet Hasse selector

Date: 2026-11-27

## 0. Verdict

The one-row cofactor selector extends exactly to the growing vector Hasse
endpoint.  Let

```text
B:Z^n -> Z^s,       C:Z^n -> Z^r,
A=[B;C],            rank B=s, rank A=s+r.             (0.1)
```

For every column chart `J` of size `s+r`, the Hodge dual of the `s` rows of
`B_J` is an integral `r`-vector

```text
omega_J in Lambda^r Z^n,
```

supported on `J`.  It satisfies

```text
(Lambda^r C)(omega_J)=det(A_J)=E_J in Z.              (0.2)
```

The two complete-chart identities are

```text
sum_J E_J^2=det(A A^T),
sum_J ||omega_J||^2=binom(n-s,r) det(B B^T).           (0.3)
```

Consequently at least one actual chart with `E_J!=0` obeys

```text
||omega_J||/|E_J|
 <=sqrt(binom(n-s,r) det(BB^T)/det(AA^T)).             (0.4)
```

Writing `P_B` for orthogonal projection onto `ker B_R`, the Schur complement

```text
G_Q=C P_B C^T                                         (0.5)
```

is the quotient Gram of the `r` Hasse rows, and

```text
det(AA^T)=det(BB^T) det(G_Q).                          (0.6)
```

Thus (0.4) becomes

```text
||omega_J||/|E_J| <=sqrt(binom(n-s,r)/det G_Q).        (0.7)
```

No primitive Bezout synthesis, scalar generator `a_N`, Vandermonde inverse,
or random chart theorem is needed.  The nonzero integer `E_J` is already a
valid product-formula certificate.

For `r=h+1=N^(3/5+o(1))` and polynomial ambient rank, the chart factor has

```text
log binom(n-s,r)=O(r log N)=N^(3/5+o(1)),              (0.8)
```

well below `N^(27/20)`.  Therefore the unique metric field is a same-object
lower bound for `det G_Q`.  The TSym Hodge audit supplies a positive
rank-`r` Gram with an `O(h^2)` determinant ledger, but it is not yet proved
to equal (0.5) for the actual relation/relative-Rees endpoint.  That based
Schur-complement comparison is the remaining bridge.

```text
RANK_R_LITERAL_CHART_SELECTOR:                  PROVED
CERTIFICATE_INTEGER:                            E_J=det(A_J)!=0
PRIMITIVE_SCALAR_RETURN_REQUIRED:               FALSE
CHART_SELECTION_LOG_COST_EXPONENT:              3/5
QUANTITATIVE_OWNER:                             det(C P_B C^T)
TSYM_HODGE_GRAM_SAME_OBJECT_IDENTIFICATION:      OPEN
SCHANUEL_PROVED:                                FALSE
```

## 1. Construction of the chart exterior

Order the columns of `J`.  For each `r`-subset `L` of `J`, let `K=J\L`.
The `L` coordinate of `omega_J` is the signed minor `det(B_K)`, with the
Laplace sign for selecting `K` in the first `s` rows.  Hence `omega_J` is
the Hodge star of the row wedge of `B_J`.  Laplace expansion along the last
`r` rows proves (0.2).

The squared Euclidean norm is

```text
||omega_J||^2=sum_(K subset J, |K|=s) det(B_K)^2
             =det(B_J B_J^T).                         (1.1)
```

On summing over `J`, each fixed `s`-minor `K` occurs once for every choice
of `r` additional columns, namely `binom(n-s,r)` times.  Ordinary
Cauchy--Binet then proves the second identity in (0.3); applying it directly
to `A` proves the first.

If every nonzero chart violated (0.4), summing the squared violations would
contradict (0.3).  This is an exact deterministic selector even though it is
phrased existentially.

## 2. Quotient Gram identity

Block Gaussian elimination of

```text
A A^T=[[BB^T,BC^T],[CB^T,CC^T]]
```

gives

```text
det(AA^T)=det(BB^T)
 det(CC^T-CB^T(BB^T)^(-1)BC^T).
```

The second factor is exactly `det(C P_B C^T)`, proving (0.6).  This is the
correct growing replacement for the rank-one quotient covolume.  It also
shows why ambient positivity is insufficient: the Gram must be the Schur
complement for the same rows `B,C` used in the integer chart.

## 3. Application contract

For the Schanuel endpoint take:

```text
B = all actual relation, conormal, returned and cylinder rows;
C = the r=h+1 actual vector Hasse/evaluation rows;
omega_J = selected exterior of literal Roy source columns.
```

If those rows satisfy the same-object analytic identity, (0.2) evaluates
the selected Roy exterior to the nonzero integer `E_J`.  Roy--Wronskian
smallness bounds its complex norm, while (0.7) controls its coefficient
exterior norm through the one quotient Gram `G_Q`.

The remaining theorem is therefore

```text
ActualReesTSymSchurComparison:
  C is the corrected relative-Rees Hasse row packet;
  C P_B C^T is based-isometric, up to charged subcritical isogeny,
      to the pulled-back TSym Hodge-dual Gram;
  the selected chart columns are the same Roy-small columns;
  returned-cylinder unit collars are eliminated before exterior charging.
```

The last clause is necessary: repeating the returned charged minor over all
Gamma cells has forbidden exponent `9/5`, while its private unit collars
have unit Smith content.

## 4. Reproduction

Run

```text
python computations/check_t4_sixterm_rankr_cauchy_binet_hasse_selector.py
```

The checker verifies the signed exterior construction, both sum-of-squares
identities, the selector inequality and Schur complement formula on exact
integer matrices, then checks the active exponent margin.
