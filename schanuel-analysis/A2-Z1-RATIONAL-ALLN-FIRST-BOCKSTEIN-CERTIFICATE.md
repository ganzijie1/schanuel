# A=2, z=1: rational all-n first-Bockstein certificate

Date: 2026-11-27

## 0. Result

For every `n>=7`, let

```text
H_n(q)=det(q^(jm) b_a(m)b_k(j))_(j,a),(m,k),
b_0(t)=1, b_1(t)=t, b_2(t)=binom(t,2),
mu_n=n(n-1)(n-2)/2+n+7.
```

Over `Q[[q]]`, the exact initial order is

```text
ord_q^Q H_n=mu_n.                                      (0.1)
```

The proof uses a closed rational tropical dual, a finite block-state rank
calculation, and a first Bockstein whose determinant is always `+/-81`.
It is valid in all four residue classes, not merely rho two.

Combining (0.1) with the four-residue binary theorems in
`A2-Z1-RHO2-ALLD-FIRST-BOCKSTEIN-CERTIFICATE.md` and
`A2-Z1-BINARY-REMAINING-RESIDUES-ALLD-CERTIFICATE.md`, including the exact
small-order audit `7<=n<=15`, gives

```text
ord_q^Q H_n = ord_q^F2(H_n mod 2)=mu_n,  n>=7.        (0.2)
```

Together with the previously exact orders `n=3,4,6`, this proves
`BinaryDoubleHasseStrictness` for `n=3,4` and every `n>=6`.  The genuine
first-page singularity at `n=5` has
`v_2(content(H_5))=v_2(lowest(H_5))=3`, so its second Smith page separately
closes the primitive-content equality.  Hence `TwoPrimaryPrimitiveContent`
is proved for every `n>=3`.

## 1. Closed rational dual

Put `E=binom(n-1,2)`.  The row potentials are

```text
u_(0,a)=4,
u_(j,a)=(n-2)j-binom(j,2)+3                  (1<=j<=n-4),
u_(n-3,a)=E+a,
u_(n-2,a)=E+2a,
u_(n-1,a)=E+3a.
```

The column potentials are

```text
v_(0,k)=-E,
v_(1,k)=-E+n-4,
v_(m,k)=-E+(n-4)m-binom(m-2,2)               (2<=m<=n-3),
v_(n-2,k)=-4+k,
v_(n-1,k)=-4+2k.
```

For an interior supported entry, direct cancellation gives

```text
jm-u_(j,a)-v_(m,k)=binom(n-1-j-m,2)>=0.               (1.1)
```

The generalized binomial on the right is nonnegative at every integer.
The finitely many first/last row and column types reduce to a fixed boundary
table and are also nonnegative.  A zero-cost perfect matching is explicit.
The first three row levels consume the last three column levels; levels
`3,...,n-5` use `(j,a)->(n-1-j,a)`; level `n-4` uses the fixed type cycle
`a->(2,0,1)` at column level three; and the final three row levels consume
column levels `0,1,2` with column types `1,2,0`.  The first three-level
boundary permutation is printed in the checker.  Hence the dual is optimal.

Its objective is

```text
beta_n=mu_n-(n-5).                                    (1.2)
```

## 2. Constant-layer kernel

Reverse the column levels by `p=n-1-m`.  Away from the three-level
boundaries, (1.1) shows that the constant layer has only the two block
diagonals

```text
p=j, p=j+1.
```

Each nonzero `3 by 3` block is the rank-one outer product

```text
C_m B_j^t,
C_t=(1,t,binom(t,2))^t.                               (2.1)
```

The first three row levels form a fixed initial block.  Its solution space
has dimension three and projects surjectively to the next three-coordinate
endpoint.  The first ordinary rank-one relation changes that endpoint to

```text
ker B_3^t
```

and raises the path dimension by one.  Inductively, after row level `j`,
the endpoint is

```text
ker B_j^t
 = <(-j,1,0)^t,(-binom(j,2),0,1)^t>,                 (2.2)
```

and every subsequent ordinary level raises the path dimension by exactly
one.  The fixed final four-level block has a one-dimensional solution over
the incoming two-dimensional endpoint.  Counting gives

```text
nullity A_(n,0)=3+(n-7)+1-2=n-5.                     (2.3)
```

An explicit right-null basis consists of one vector at each column level
`3<=m<=n-4`,

```text
K_m at level m = (binom(r+1,2),-r,1), r=n-m-2,
```

and one fixed terminal vector

```text
-3e_(n-4,0)+e_(n-4,1)
+3e_(n-3,2)-3e_(n-2,2)+e_(n-1,2).                    (2.4)
```

The left-null basis has the analogous level vectors for `3<=j<=n-5`,
followed by two fixed four-level terminal vectors printed in the checker.
Direct substitution proves they lie in the two kernels; (2.3) proves their
completeness.

## 3. First Bockstein

For the ordinary level vectors, the elementary identity

```text
(1,z,binom(z,2)) dot (binom(r+1,2),-r,1)
 = binom(z-r,2)                                       (3.1)
```

reduces every Bockstein entry to a scalar binomial.  Degree-one edges occur
on the next two anti-diagonals

```text
j+m=n-3 or j+m=n.
```

In the explicit bases, for `n>=10` the Bockstein matrix has:

```text
internal/internal entry 1 iff j+m in {n-3,n};
terminal column entries 9,1 in internal rows j=3,4;
first terminal row entry -1 in internal column m=4;
last terminal row entries 9,3 in internal columns m=3,4;
all other entries zero.                                (3.2)
```

After writing `q=n-7`, the internal rows and columns form a three-step
chain.  In a symbolic boundary matrix with terminal entries `a,b,c,d,e`,
Laplace elimination leaves only

```text
det B_n = +/- a c d;
```

the entries `b,e` do not occur.  Here `(a,c,d)=(9,-1,9)`.  Adding four
internal rows and columns repeats the same permutation block and gives

```text
det B_(n+4)=det B_n.                                  (3.3)
```

The four bases `n=10,11,12,13` give respectively

```text
-81, 81, 81, -81.
```

The small boundary bases `n=7,8,9` give `81,81,-81`.  Therefore

```text
det B_n in {81,-81} for every n>=7.                   (3.4)
```

The first-Bockstein lemma now raises the normalized determinant by exactly
`n-5`.  Adding (1.2) proves (0.1).

The factor `81` is odd.  It is consistent with the previously observed odd
residual torsion and is harmless for the 2-primary statement.  No standard
confluent-alternant identity is imported; the lower contractions are handled
by the explicit constant layer and Bockstein.

## 4. Status

```text
rational closed dual for every n>=7                         PROVED;
rational constant-layer nullity n-5                         PROVED;
rational first-Bockstein determinant +/-81                  PROVED;
ord_q^Q H_n=mu_n for every n>=7                             PROVED;
rational/binary initial-order equality for every n>=7        PROVED;
binary leading coefficient one for every n>=7                PROVED;
BinaryDoubleHasseStrictness for n=3,4 and every n>=6          PROVED;
n=5 first binary page                              SINGULAR, CLOSED PAGE2;
TwoPrimaryPrimitiveContent for every n>=3                     PROVED;
Masullo 940-page material                    EXCLUDED_FALSE_PROOF;
Schanuel                                             NOT CLAIMED.
```

Run

```powershell
python computations/check_a2_z1_rational_alln_first_bockstein_certificate.py
```

for the exact finite-template and explicit-basis certificate.
