# T4 log-Toeplitz saturated-layer recurrence audit

Date: 2026-11-27

## 0. Verdict

Put `L=log(1+z)` and `gamma_i=L^i/i!`.  The endpoint exchange has the
following exact, integral filtered recurrence:

```text
z^r gamma_i
 = sum_(h>=r) r! S(h,r) binom(i+h,i) gamma_(i+h),   (0.1)
```

where `S(h,r)` is a Stirling number of the second kind.  After multiplying by
`z^m`, all terms with `i+h<q` are owned old columns and the remaining terms
form a strict high-log-order tail.  For `r=1` this is the endpoint identity
used in the log-Toeplitz normal form.

Every complete consecutive `q`-row window of the tail Pascal matrix is
unimodular:

```text
det ( binom(lq+a,i) )_(0<=a,i<q) = 1.              (0.2)
```

Thus a complete high-log window creates no prime loss of its own.  This is a
useful block elimination theorem, but it does **not** yet prove the desired
endpoint bound: the high `gamma_j` in (0.1) are virtual columns, not columns
of the old lattice.  Returning them to shifts `m<B` while respecting the
non-unimodular factorial row normalization is exactly the remaining
saturated-layer problem.

There is a second exact recurrence.  With

```text
theta=(1+z)d/dz,
E_(a,i)=(1+z)^a gamma_i,
u_n(F)=n![z^n]F,
```

one has

```text
u_n((theta-a)F)=u_(n+1)(F)+(n-a)u_n(F).             (0.3)
```

Consequently the cascade

```text
P_B(theta)=product_(0<=a<B)(theta-a)^q              (0.4)
```

annihilates every old block and acts on the endpoint block by an integral
triangular matrix with diagonal `(B!)^q`.  This gives a strict integral
state recurrence for every tail, rather than a determinant estimate.

The naive statement that each independent factor in (0.3) contributes at
most one layer per `p`-power scale is false: the same scale occurs in several
factors and in each of the `q` repeated copies.  Any valid logarithmic proof
must first saturate/cancel the complete Pascal windows and charge only the
remaining boundary state.

```text
STIRLING_PASCAL_TAIL_RECURRENCE:                    PROVED
CONSECUTIVE_PASCAL_WINDOW_UNIMODULARITY:            PROVED
THETA_CASCADE_INTEGRAL_RECURRENCE:                  PROVED
ENDPOINT_CASCADE_DIAGONAL:                          (B!)^q
INDEPENDENT_FACTOR_ONE_SCALE_CHARGE:                FALSE
CRITICAL_LAYER_ZERO_GAIN:                           PROVED_BY_DELTA_INDUCTION
SATURATED_LAYER_EXCHANGE_LOG_BOUND:                 OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. Strict shift/log-order recurrence

The exponential generating function for the Stirling numbers gives

```text
(exp(L)-1)^r=r! sum_(h>=r) S(h,r)L^h/h!.
```

Since `z=exp(L)-1` and

```text
(L^h/h!)(L^i/i!)=binom(i+h,i)L^(i+h)/(i+h)!,
```

(0.1) follows with integer coefficients.  Truncated modulo `z^(T+1)`, the
sum is finite because `ord_z(gamma_(i+h))=i+h`.

For an old shift `m<B`, split (0.1) as

```text
z^(m+r) gamma_i
 = sum_(h>=r, i+h<q) r!S(h,r)binom(i+h,i)z^m gamma_(i+h)
   + R_(m,r,i)^(q,T).                               (1.1)
```

The displayed first sum is an integral combination of actual old columns.
The remainder has strictly larger log order.  If `q-i>=r`, its first possible
row is `m+q` and its leading coefficient is

```text
r! S(q-i,r) binom(q,i).                             (1.2)
```

This gives several compatible eliminations of the same endpoint column, one
for every available left shift `r`.  They must be saturated jointly; treating
them as independent denominators double-counts torsion.

## 2. Complete Pascal windows are free

For `r=1`, the coefficient from endpoint order `i` to high log order `j` is
`binom(j,i)`.  For any integer `x`, the polynomials
`binom(x,i)`, `0<=i<q`, form the standard integral basis of numerical
polynomials of degree below `q`.  Evaluation at `q` consecutive integers is
therefore the product of two unitriangular integer changes (translation in
the binomial basis and consecutive finite differences).  Hence (0.2) holds.

Equivalently, direct finite differences transform the matrix in (0.2) to an
upper unitriangular matrix.  The inverse is integral.  Complete consecutive
tail windows can therefore be exchanged without any `p`-adic cost.

This theorem is deliberately stated for the coefficient matrix, not for the
whole old column lattice.  The symbols `gamma_j`, `j>=q`, are not owned old
columns.  Promoting (0.2) directly to a lattice equality would silently add
precisely the high-order divided-log columns whose return is at issue.

## 3. Integral theta cascade

The exponent form is integrally equivalent to the shift form because

```text
z^m=(exp(L)-1)^m=sum_(a=0)^m (-1)^(m-a)binom(m,a)(1+z)^a
```

is a lower-unitriangular integer change in `m`.  Also

```text
(theta-a)E_(a,i)=E_(a,i-1),
```

with `E_(a,-1)=0`, so `(theta-a)^q` kills the entire old `a`-block.
Formula (0.3) follows by differentiating `F` and `zF'` at zero.  It shows that
each factor is the integral bidiagonal update

```text
x_n -> x_(n+1)+(n-a)x_n.                            (3.1)
```

On the endpoint block `a=B`, put `N gamma_i=gamma_(i-1)`.  Then

```text
P_B(theta) E_(B,i)
 =(1+z)^B product_(r=1)^B(r+N)^q gamma_i.           (3.2)
```

In the ordered basis `gamma_0,...,gamma_(q-1)`, the matrix in (3.2) is upper
triangular; its diagonal is the constant
term `product_(r=1)^B r^q=(B!)^q`.  This proves the endpoint cascade claim.

## 4. Why the scale charge is not yet a proof

In (3.1), for fixed `n`, several numbers among `n,n-1,...,n-B+1` can be
divisible by the same prime power, and every factor occurs `q` times.  For
example, at `(n,B,q,p)=(4,3,2,2)`, the factors `4,3,2` occur twice; four of
the six copies are divisible by `2`, while two are divisible by `4` or `2`
at positive order.  Hence a factor-by-factor assertion of one layer per scale
is false.

The surviving route is more specific:

1. use (0.2) to remove complete consecutive Pascal windows integrally;
2. identify the single truncated boundary state that is not paired with a
   complete window;
3. prove that after the common factorial baseline is removed, its Smith
   exponent receives at most one contribution for each scale `p^s<=T`.

Step 3 remains open.  The recurrences above reduce it to a concrete boundary
Smith problem; they do not solve it by themselves.

## 5. Critical layer

At `T=B+q-1`, the first endpoint tail is the scalar

```text
(T!/q!)e_T
```

in the actual falling-factorial row lattice.  Thus zero gain at this layer is
equivalent to the explicit membership

```text
z^T/q! belongs to M_B(T+1).                         (5.1)
```

The separate critical missing-corner audit proves (5.1) for arbitrary
`B,q>=2` and every prime.  Apply the determinant-one two-node identity to
`Delta^(B-2)f`; expansion of the differences gives an integer Bezout
combination of the original Hasse jets and last coordinate `T!/q!`.
Exact HNF/Smith checks remain as independent consistency tests.  This closes
the critical scalar boundary only; the multirow noncritical boundary state
and its logarithmic exchange bound remain open.

## 6. Reproduction

Run:

```powershell
python computations/check_t4_log_toeplitz_saturated_layer_recurrence.py
```
