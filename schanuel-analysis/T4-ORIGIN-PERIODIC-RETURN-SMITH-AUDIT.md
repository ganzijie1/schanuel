# Origin-filtered periodic-return Smith audit

Date: 2026-11-27

## Verdict

Let

```text
K_(A,B,T)={P in Z[Z,W]: deg_Z P<=A, deg_W P<=B,
                         (D^hP)(0,1)=0 for 0<=h<T},
D=partial_Z+W partial_W,
R_1(P)=P(Z,1).
```

The periodic return has an exact integral description.  Write

```text
P(Z,W)=q(Z)+sum_(j=1)^B s_j(Z)(W^j-1).
```

Then `q(0)=0`.  If `x=(q_1,...,q_A)^t` is the ordinary coefficient vector
of `q`, define, for `1<=h<T`, `0<=i<=A`, and `1<=j<=B`,

```text
L[h,(i,j)] = (h!/(h-i)!) j^(h-i)   if h>i, and 0 otherwise,
J[h,i]     = i! delta_(h,i),        1<=i<=A.             (1)
```

The exact nonzero return image is the lattice

```text
Lambda_(A,B,T)={x in Z^A : Jx belongs to L Z^((A+1)B)}.  (2)
```

This formula includes the ordinary-derivative factorials `i!`; replacing
them silently by divided derivatives changes the Smith problem.

When

```text
T-1 <= (A+1)B,                                          (3)
```

the matrix `L` has row rank `T-1`.  Hence over `Q`, `R_1(K)` has exactly
rank `A`: every polynomial of degree at most `A` with zero constant term is
a rational return.  The zero-return part, which must not be counted as
periodic information, has rank

```text
rank(K intersect ker R_1)=(A+1)B-(T-1).                 (4)
```

The row-rank assertion is the truncated confluent exponential-Vandermonde
statement for the functions `Z^i(exp(jZ)-1)`: their first
`(A+1)B` nonconstant Taylor rows form a nonsingular square matrix, so every
prefix has full row rank.

Thus `T>A` does **not** kill the return.  It creates a finite-index lattice
inside the `A` nonconstant return directions while leaving a large
`q=0` kernel.

There is genuine finite-place content, but it is not a free or simply
diagonal multiplicity gain.  The exact index is

```text
[Z^A:Lambda]
 = [col_Z(L,J):col_Z(L)]
 = det HNF(L) / det HNF([L J]).                         (5)
```

Saturation sends `Lambda` back to `Z^A` and erases every nonunit Smith
factor.  Consequently no primitive minor may retain (5) after saturation
unless a same-object construction explicitly carries the unsaturated
covolume and charges it once.

```text
PERIODIC RETURN RANK OVER Q: A
ZERO-RETURN KERNEL RANK: (A+1)B-(T-1)
EXACT INTEGER IMAGE: equation (2)
T>A FORCES q=0: FALSE
FINITE SMITH CONTENT: TRUE
NAIVE PRIMORIAL DIAGONAL FORMULA: FALSE
SMITH CONTENT SURVIVES SATURATION: FALSE
SCHANUEL PROVED: FALSE
```

## Exact small Smith images

The columns below are HNF bases of `Lambda`; Smith factors describe
`Z^A/Lambda`.  `content_i` is the gcd of the `i`-th return coefficient over
all valid returns.

| `(A,B,T)` | HNF basis | Smith factors | coefficient contents | index |
| --- | --- | --- | --- | ---: |
| `(1,2,4)` | `[6]` | `6` | `6` | `6` |
| `(2,2,5)` | `diag(6,2)` | `2,6` | `6,2` | `12` |
| `(2,3,8)` | `diag(210,6)` | `6,210` | `210,6` | `1260` |
| `(2,3,9)` | `[[420,210],[0,24]]` | `6,1680` | `210,24` | `10080` |
| `(3,3,8)` | `diag(210,6,2)` | `2,6,210` | `210,6,2` | `2520` |
| `(3,3,10)` | `diag(210,6,6)` | `6,6,210` | `210,6,6` | `7560` |
| `(4,3,9)` | `diag(210,6,2,2)` | `2,2,6,210` | `210,6,2,2` | `5040` |

The non-diagonal `(2,3,9)` line is decisive: neither the image nor its
coordinate orders are given by an unconditional primorial diagonal.  Prime
powers and cross-coordinate congruences occur.  Therefore finite examples
may guide a conjecture, but they do not license multiplying independent
per-coordinate gains.

## Exact prime and factorial ledger

For every prime `p`, the complete answer is already encoded without a
genericity assumption:

```text
v_p[Z^A:Lambda]
 = v_p delta_(T-1)(L)-v_p delta_(T-1)([L J]),           (6)
```

where `delta_r(M)` is the gcd of the `r` by `r` minors.  The gcd of the
`i`-th coefficient over all returns is similarly

```text
g_i = delta_(T-1)([L J_(k!=i)])
      / delta_(T-1)([L J]),                             (7)
```

and the scalar content forced on every return is `gcd_i g_i`.  Equations
(6)--(7), together with the `i!` diagonal in `J`, are the general
factorial/prime-divisibility statement.  They remain valid when the HNF is
non-diagonal and show exactly which prime powers occur.

One tempting shortcut is invalid.  Modulo `p`, the color transition has
characteristic polynomial dividing `(X^p-X)^(A+1)`, but ordinary
differentiation is not observable in degree at least `p`: `partial_Z(Z^p)=0`
modulo `p`.  Moreover the integral kernel need not reduce onto the full
mod-`p` kernel when the origin-jet cokernel has `p`-torsion.  A recurrence
argument alone therefore does **not** prove a universal primorial content.
This is why the audit retains the exact minor formula instead of announcing
an unproved asymptotic Smith law.

The full index in (6) can be much larger than the scalar content in (7), but
it is an `A`-dimensional exterior quantity.  Establishing its asymptotic
formula, its archimedean covolume, and its survival in the actual
Common--Roy determinant would all still be required before it could be used
as multilevel-theta accumulation.

## Highest-Smith-factor counterexample and geometric levels

The highest Smith factor is not a divisor of every coordinate vector.  For
`(A,B,T)=(2,2,5)`, the return image is `diag(6,2)Z^2`, so its quotient has
Smith factors `2,6`.  Nevertheless

```text
P=2Z^2+(-16-4Z)(W-1)+(8-3Z)(W^2-1)                    (8)
```

satisfies `(D^hP)(0,1)=0` for `0<=h<5` and returns

```text
P(Z,1)=2Z^2.                                           (9)
```

This selected return has content only `2`; its component on a Smith chart
carrying the factor `6` may be zero.  Thus the largest invariant factor of
the image cokernel cannot be credited to an arbitrary single Roy vector.

The same issue persists for geometric returns

```text
R_(3^n): P -> P(Z,3^n).                                (10)
```

Each level has its own evaluated image lattice and its own Smith covectors.
There is already a same-vector two-level counterexample at `(A,B,T)=(2,2,5)`:

```text
P=W^2+16W-17-(8W+10)Z-2Z^2.                            (11)
```

Its first five origin jets vanish, while

```text
R_3(P) = 40-34Z-2Z^2,       coefficient content 2,
R_9(P) = 208-82Z-2Z^2,      coefficient content 2.     (12)
```

The complete evaluated image lattices have

| level | Smith factors | full index | content of this same `P` |
| ---: | --- | ---: | ---: |
| `c=3` | `2,2,8` | `32=(3-1)^5` | `2` |
| `c=9` | `2,2,8192` | `32768=(9-1)^5` | `2` |

This is actually an infinite-level counterexample.  For every odd integer
`c`,

```text
R_c(P)=(c^2+16c-17)-(8c+10)Z-2Z^2.
```

All coefficients are even and the leading coefficient is exactly `-2`.
Hence the content is exactly `2` for every odd `c`, in particular for every
geometric level `c=3^n`.

Thus even when the full index is exactly the attractive power
`|c-1|^T`, the same selected vector need not read the highest cyclic factor,
let alone the product of all factors.  Accumulation on one selected
auxiliary polynomial requires a **simultaneous transversality theorem**: one
fixed `P_N` must have nonzero image in the chosen highest cyclic quotient at
every credited level, and those quotients must map to one common
unsaturated determinant line.  Neither the index formula nor origin
filtering supplies that theorem.  Separate Smith bases at the levels may
rotate, and the explicit vector (11) defeats the claimed highest-factor
readout at both levels simultaneously.

Accordingly, multilevel `3^n` return does not presently produce a finite
place gain readable from a single Roy vector.  The missing condition is not
another index computation; it is same-vector, same-line nonvanishing plus a
once-paid comparison of all level lattices.

## Branch return

Put `tau=2 pi i`.  Periodicity gives

```text
P(tau n, exp(tau n))=P(tau n,1)=q(tau n).              (13)
```

For a nonzero return, `q` has at most `A` complex roots, so it cannot vanish
on all nonzero branch integers.  Evaluation at `n=1,...,A` is injective and
has determinant

```text
det((tau n)^i)_(1<=n,i<=A)
 = tau^(A(A+1)/2) product_(k=1)^A k!.                  (14)
```

This separates two costs:

1. the arithmetic return index `[Z^A:Lambda]` from (5);
2. the branch Vandermonde/factorial index in (14).

They cannot be counted as the same gain.  Moreover `tau` is transcendental,
so (14) is not by itself an algebraic norm to which the ordinary product
formula applies.  The `q=0` kernel contributes neither branch values nor a
nonzero determinant and must be discarded before any multiplicity count.

The current conclusion is therefore precise but negative for immediate
closure: origin filtration creates real finite Smith content on nonzero
periodic returns, but no asymptotic rank-one content theorem has yet been
verified; the large index is exterior and unsaturated, and the branch
determinant lacks the required algebraic product-formula owner.

## Reproduction

Run:

```powershell
python computations/check_t4_origin_periodic_return_smith.py
```

The checker verifies the rank/kernel formulas, all displayed HNF and Smith
data, the non-diagonal and highest-Smith counterexamples, the exact minor
content formulas, the same-vector `3,9` counterexample, and the exact branch
determinant (14).
