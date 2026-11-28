# A=2, z=1: filtered termination and the primitive-content route

Date: 2026-11-26

## 0. Outcome

The multilevel Schur process has not been proved to terminate in every
order.  This note records two exact advances and two strict no-go results.

First, the original `3n` interpolation determinant admits an integer-base
certificate which bypasses any prescribed Darboux layer.  Put

```text
D_n(q)=det(q^(jm) m^a j^k)_(j,a),(m,k),
0<=j,m<n, 0<=a,k<=2.                                  (0.1)
```

(The omitted `1/a!` only rescales the determinant.)  Write

```text
D_n(q)=q^nu c_n F_n(q),
F_n in Z[q] primitive, F_n(0)!=0.                      (0.2)
```

Then the following elementary criterion is exact:

```text
F_n(0) odd  ==>  D_n(2)!=0.                            (0.3)
```

Indeed `F_n(2)=F_n(0) mod 2`.  The stronger identity

```text
F_n(0)=+/-1                                             (0.4)
```

holds in exact symbolic calculations for `3<=n<=8`, but is false at the
next order:

```text
|F_9(0)|=81.                                            (0.5)
```

The parity needed in (0.3) survives this exact counterexample.  Thus the
valid all-order target is that `F_n(0)` is odd, not that it is a unit over
`Z`.

Second, local Smith elimination over `Z/p^K Z` gives a basis-independent
meaning to the number of required filtered lifts.  For the even balanced
orders inspected exactly, the invariant-factor valuations of `E_(2d)` are

```text
d=3,4,5,7,9,...,30:       0^d,1^d;
d=8, p=17:                0^8,1^7,2^1.                 (0.6)
```

Here the ellipsis denotes only the explicitly checked legal primitive
divisors listed by the checker; it is not an all-order statement.  Formula
(0.6) confirms that the singular `Phi_8` is exactly one extra invariant
factor, rather than a failure of the total matrix.  No inspected even order
requires depth greater than two, but this bounded scan cannot prove a
uniform depth bound.

## 1. Why the primitive-content criterion is legitimate

Every entry of (0.1) lies in `Z[q]`, so `D_n(q)` does too.  If it is not the
zero polynomial, remove its lowest power of `q` and the positive gcd of all
remaining coefficients.  The result `F_n` is a primitive integer
polynomial with nonzero constant term.  Reducing at the particular integer
base `q=2` gives

```text
F_n(2) == F_n(0) (mod 2).
```

Consequently an odd constant term cannot vanish at two.  This is a proof of
(0.3), not a heuristic about roots.

The exact small-order data are

```text
n       ord_q D_n       |lowest coefficient| / content
3            9                         1
4           22                         1
5           43                         1
6           72                         1
7          119                         1
8          183                         1
9          268                        81.               (1.1)
```

The `n=9` line refutes the tempting assertion that the lowest nonzero
coefficient always generates the full coefficient-content ideal.  The
missing all-order statement is only its 2-primary version:

```text
v_2(lowest nonzero coefficient)=v_2(coefficient content). (1.2)
```

This is a successive kernel-cokernel resultant problem: the coefficient
content is the integral determinantal ideal, while the lowest coefficient
is the last nonzero associated-graded determinant.  Equality (1.2) says
that the quotient has no residual 2-torsion; odd residual torsion such as
the factor `81` at `n=9` is harmless at `q=2`.

This formulation is stronger and safer than selecting `Phi_d`, `U_d`, or
any other preassigned page of the filtration.

## 2. Two routes which do not prove the theorem

### 2.1 Lowest 2-adic assignment layer

At `q=2`, a nonzero entry of (0.1) has valuation

```text
jm + a v_2(m) + k v_2(j).                              (2.1)
```

After optimal assignment, all leading units are one modulo two.  Hence the
first associated-graded determinant is the determinant over `F_2` of the
tight-edge graph.  It is full rank at `n=3`, but is deficient in every
checked order `4<=n<=40`.  Thus ordinary unique-minimum or first-page
assignment arguments do not establish (0.3).  Higher torsion/content is
essential, exactly as in the Darboux filtration.

### 2.2 Confluent total positivity

The matrix in (0.1) is not the doubly confluent exponential-kernel matrix.
For `K(x,y)=exp(xy)`, a mixed derivative contains lower contractions:

```text
partial_x^a partial_y^k K
 = K sum_(r<=min(a,k)) binom(a,r) binom(k,r) r!
       y^(a-r) x^(k-r).                                (2.2)
```

Our matrix retains only the `r=0` term.  These contractions cannot be
discarded by separate triangular row and column operations.  The genuine
exception `D_2=0`, while the confluent exponential kernel is nonsingular,
is already a strict counterexample to that shortcut.

Nor can one prove poisedness for every real `q>1`.  At `n=5`, exact
factorization includes

```text
q^8-2q^7-8q^6-14q^5-26q^4-14q^3-8q^2-2q+1,            (2.3)
```

which has a positive real zero approximately `4.6555842534`.  The desired
statement is genuinely arithmetic at the integer base two.

## 3. Basis-independent filtered depth

Let `M` be an integral matrix over `Z_p`, known modulo `p^K`.  Repeatedly
choose an entry of least valuation in the remaining corner, move it to the
pivot, and clear its row and column using its unit part.  The resulting
diagonal valuations below `K` are the Smith invariant valuations.  This
uses only invertible row and column operations over `Z/p^K Z` and therefore
does not depend on a choice of kernel or cokernel complements.

Applied to the exact pole-cleared formula

```text
p^e E_n=[J,H0+D0 H0 D0^(-1)],                          (3.1)
```

this algorithm measures all successive kernel-to-cokernel pages at once.
For `(d,p)=(8,17)`, (0.6) proves one valuation-two invariant and no deeper
one.  For the other explicitly checked even samples through `d=30`, every
positive invariant has valuation one.  This is finite regression evidence
about depth, not a termination theorem.

## 4. Exact remaining target

Either of the following would finish the second Darboux nondegeneracy:

1. **TwoPrimaryPrimitiveContent:** prove (1.2), equivalently that `F_n(0)`
   is odd, for every `n>=3`.  The stronger unit claim (0.4) is refuted.
2. **FilteredTermination:** prove that the local Smith filtration of the
   balanced primitive-divisor model has no infinite invariant valuation in
   every order.

The first target is now the cleaner one: it directly identifies the final
associated-graded resultant with the primitive coefficient ideal and is
independent of how many intermediate pages vanish.

```text
primitive-content implication (0.3)             PROVED;
F_n(0)=+/-1 for 3<=n<=8                          EXACT FINITE CERTIFICATES;
unit-strength primitive-content claim            REFUTED AT n=9;
|F_9(0)|=81, hence still odd                      EXACT FINITE CERTIFICATE;
first 2-adic assignment layer                    SYSTEMATICALLY INSUFFICIENT;
confluent-total-positivity shortcut              REFUTED;
all-real-q>1 poisedness                          REFUTED;
local Smith depth at listed balanced samples     EXACT FINITE CERTIFICATES;
all-order primitive content / termination        OPEN;
det E_n !=0 for every n>=3                       OPEN;
PBH                                               NOT CLAIMED;
Schanuel                                          NOT CLAIMED.
```

Run

```powershell
python computations/check_a2_z1_filtered_termination_primitive_content.py
```

for the low-memory exact checks.  The program labels every bounded scan as
finite evidence.  Set `A2_EXTENDED_SYMBOLIC=1` to recompute the more costly
exact `n=8,9` primitive constants, including the counterexample (0.5).
