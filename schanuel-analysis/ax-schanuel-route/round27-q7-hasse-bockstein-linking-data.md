# Round 27: `Q=7` Hasse--Bockstein and linking test

## Scope

Round 19 proved one clean nonvanishing result for `Q=7`, sheets `01`,
`K=6`, modulo `293`.  It did not classify exceptional primes.  This round
tests the same fixed fibre and sheet pair at the first convenient ordinary
rank-degeneration prime and at a second independent prime.  It also includes
the smallest permitted even starting weight `K=4`.

This is a fixed-fibre calculation at `lambda=-1/2`.  It does not compute the
collected Tate-cusp q-series and therefore makes no assertion about global
q-content.

## 1. Selected exceptional rank primes

For dimension `48`, a one-page Bockstein calculation is sufficient when

\[
 t_p=\frac{p-1}{\gcd(6,p-1)}\geq24.                             \tag{1.1}
\]

The smallest scanned good ordinary prime satisfying this and exhibiting the
Hasse rank degeneration is `p=53`.  We also test `p=83`:

| `p` | `a_p` | `t_p` | Hasse power `6/gcd(6,p-1)` | multiplier | raw defect |
|---:|---:|---:|---:|---:|---:|
| 53 | -10 | 26 | 3 | -1000 | 22 |
| 83 | 12 | 41 | 3 | 1728 | 7 |

Both packet unions are square-free modulo the relevant prime.  The tested
weights are `K=4`, the smallest weight allowed in Note 485, and the Round 19
weight `K=6`.

## 2. Integral factorization

For either prime and either weight, write the raw rows as `R_0,...,R_47`.
Put `h=6/gcd(6,p-1)` and `u=a_p^h`.  Since every residue class has length at
most two, define

\[
 B_c=R_c\quad(0\leq c<t_p),\qquad
 B_{t_p+c}=\frac{R_{t_p+c}-uR_c}{p}
 \quad(0\leq c<48-t_p).                                       \tag{2.1}
\]

With

\[
 D=\operatorname{diag}(1^{t_p},p^{48-t_p}),\qquad
 P=I+u\sum_{c=0}^{47-t_p}E_{t_p+c,c},                           \tag{2.2}
\]

the checker verifies entry by entry, modulo `p^8`, the integral identity

\[
 C=(PD)B=:jB.                                                   \tag{2.3}
\]

The extra p-adic digit is retained before every division in (2.1).

## 3. Smith and linking result

For both `K=4,6`:

| prime | `Smith(C)` | `Smith(j)` | `Smith(B)` | residual length |
|---:|---|---|---|---:|
| 53 | `(0^26,1^22)` | `(0^26,1^22)` | `(0^48)` | 0 |
| 83 | `(0^41,1^7)` | `(0^41,1^7)` | `(0^48)` | 0 |

Thus `B` is unimodular.  Its torsion cokernel and its linking pairing are
zero.  Since `C=jB`, multiplication by the unit matrix `B` identifies

\[
 \operatorname{coker}(C)\simeq\operatorname{coker}(j)
 \simeq(R/p)^{48-t_p}.                                         \tag{3.1}
\]

All nonzero linking classes have order only `p`; neither `C` nor `j` has an
elementary divisor `p^2`.  Consequently these cases contain no analogue of
the nonsplit `p^2` block from `Q=5,p=41`, and there is no observed local
`p*mu` transmission block.  The raw determinant factors are exactly the
relative Hasse-comparison volume.

This is a negative but useful test: the Note 501 linking mechanism does not
automatically create a later nonunit merely because a raw determinant has a
large p-adic valuation.  A nontrivial residual quotient after Bockstein
saturation is necessary, and it is absent here.

## 4. Fixed fibre versus global content

The identities above concern coefficient evaluation at the algebraic fibre
`lambda=-1/2`.  They show that, locally at that fibre, the raw `p^22` or
`p^7` is completely explained by the comparison map `j`.

They do **not** show that the global two-vertical-sheet q-series has, or does
not have, content at `53` or `83`.  Such a statement requires a collected
Laurent/q-series computation like Round 25.  Conversely, no fixed-fibre
residual remains in these four cases that would need comparison with global
content.

No extrapolation is made to other primes, sheet pairs, weights, or levels.

## Reproduction

```text
python ax-schanuel-route/check-q7-hasse-bockstein-linking.py
```

The checker constructs the exact level-seven packets, performs the
high-weight recurrence over `Z/p^8`, checks (2.3), and repeats the Smith
calculation at two precisions.  Runtime is about six seconds.
