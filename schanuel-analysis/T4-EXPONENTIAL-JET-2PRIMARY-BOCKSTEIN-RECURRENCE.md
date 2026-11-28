# Exponential-jet 2-primary Smith and Bockstein recurrence

Date: 2026-11-28

## 0. Result

For

```text
J_T(A,B)_(h;(i,j))=(h)_i j^(h-i),
0<=h<T, 0<=i<=A, 0<=j<=B,                            (0.1)
```

where `(h)_i=h!/(h-i)!`, this note proves three all-parameter structural
statements.

1. A unimodular finite-difference transform in the `j` direction changes
   (0.1) into an explicit factorial-Stirling matrix.
2. Membership in `im J_T` is equivalent to an integer-valued-derivative
   condition on rational polynomials of degree below `T`.
3. Appending one jet has an exact kernel-fibre recurrence.  It is a necessary
   and sufficient lift algorithm, not a rank or dimension heuristic.

For a residue `g in ker(J_T mod 16)`, its connecting class

```text
beta_16(g)=[J_Tg/16] in coker(J_T)                    (0.2)
```

is killed by 16.  Thus its obstruction is purely 2-primary; odd Smith data
can never block this particular lift.  The Hurwitz-null marked residue from
the preceding audit can be tested by either the recurrence or its dual
integer-valued-polynomial criterion.

```text
FINITE_DIFFERENCE_STIRLING_NORMAL_FORM: PROVED
INTEGER_VALUED_DERIVATIVE_DUAL_CRITERION: PROVED
JET_BY_JET_KERNEL_FIBRE_RECURRENCE: PROVED
BOCKSTEIN_OBSTRUCTION_IS_2_PRIMARY: PROVED
FULL_CONFLUENT_DETERMINANT_2ADIC_ASYMPTOTIC: PROVED
HURWITZ_CLASS_ACTIVE_RANGE_UNIFORM_VANISHING: OPEN
SCHANUEL_PROVED: FALSE
```

## 1. Finite differences give the correct normal form

The exponential generating function of column `(i,j)` is

```text
sum_(h>=0) J_(h;(i,j)) z^h/h! = z^i exp(jz).          (1.1)
```

For each fixed `i`, replace node columns by forward differences:

```text
E_(i,k)=sum_(j=0)^k (-1)^(k-j) binom(k,j) E_(i,j).
                                                                    (1.2)
```

The transformation is integral triangular with diagonal one, hence
unimodular.  Its generating functions are

```text
z^i (exp(z)-1)^k.                                     (1.3)
```

Using

```text
(exp(z)-1)^k=k! sum_(n>=k) S(n,k) z^n/n!,             (1.4)
```

the transformed matrix is

```text
K_(h;(i,k)) = 0                                      if h<i+k,
              (h)_i k! S(h-i,k)                     if h>=i+k.       (1.5)
```

This proves `im K=im J` integrally, including all Smith factors.  It also
exhibits the order filtration: column `(i,k)` starts in jet degree `i+k`
with entry `(i+k)!`.  Formula (1.5), rather than the dense powers `j^h`, is
the useful input for a 2-primary recurrence.

## 2. Exact dual criterion

For `a=(a_0,...,a_(T-1)) in Q^T`, put

```text
q_a(X)=sum_(h<T) a_h X^h.                             (2.1)
```

Pairing with a column gives

```text
<a,J_(i,j)>=q_a^(i)(j).                               (2.2)
```

Let `C_T=im J_T`, a full-rank sublattice of `Z^T` while `T<=D`, where
`D=(A+1)(B+1)`.  Its dual lattice is therefore exactly

```text
C_T^vee = {a in Q^T:
 q_a^(i)(j) in Z for every 0<=i<=A, 0<=j<=B}.         (2.3)
```

The standard dual-lattice identity `C=(C^vee)^vee` gives the necessary and
sufficient membership test

```text
y in im J_T
iff sum_(h<T) a_h y_h in Z for every a satisfying (2.3).             (2.4)
```

Consequently a mod-16 jet-null residue `g` lifts to an exact integral jet
kernel precisely when

```text
(1/16) sum_(i,j) g_(i,j) q^(i)(j) in Z                (2.5)
```

for every rational polynomial `q` of degree below `T` whose derivatives
through order `A` take integer values on `0,...,B`.  This is an intrinsic
necessary and sufficient condition; it contains no choice of Smith bases.

For the marked residue

```text
G=P_dag(W^8-1)^2,                                     (2.6)
```

write `P_dag=sum p_(i,s) Z^iW^s`.  Its functional in (2.5) is

```text
sum_(i,s) p_(i,s) [q^(i)(s+16)-2q^(i)(s+8)+q^(i)(s)]. (2.7)
```

Thus the Hurwitz mask becomes exactly a step-eight second finite difference
on the dual integer-valued-derivative module.  This explains why ordinary
rank calculations miss the relevant arithmetic.

## 3. Jet-by-jet kernel-fibre recurrence

Let `r_h` denote row `h` of `K`, and define the integral prefix kernel

```text
E_h={x in Z^D: r_0x=...=r_(h-1)x=0}.                  (3.1)
```

Set

```text
d_h=gcd {r_h x: x in E_h},                            (3.2)
```

with `d_h=0` if the displayed set is zero.  Suppose an integer vector `x_0`
has already solved the first `h` equations `K_(<h)x=y_(<h)`.  Every other
prefix solution is `x_0+E_h`, so the attainable next coordinates are

```text
r_h x_0+d_h Z.                                        (3.3)
```

Therefore the prefix lifts through jet `h` if and only if

```text
y_h-r_hx_0 = 0 mod d_h.                               (3.4)
```

When (3.4) holds, a Bezout vector in `E_h` updates `x_0`; then intersecting
with `ker r_h` produces `E_(h+1)`.  Equations (3.1)--(3.4) are an exact
stable recurrence for arbitrary `A,B,T`.  Applying it to
`y=-J_TG/16` decides the prescribed Hurwitz lift.

Only the 2-primary part is needed here.  Indeed

```text
16 beta_16(G)=[J_TG]=0 in coker(J_T).                 (3.5)
```

Hence the class has no odd-primary component.  In (3.4), odd divisibility
is automatic for this target; one only tracks the residues modulo
`2^min(4,v_2(d_h))` together with the updated prefix section.  This reduces
the active computation from enormous integer HNF entries to four binary
layers, while remaining exact for the mod-16 lift question.

The recurrence also explains why a list of Smith invariant factors alone
is insufficient: it records the abstract cokernel, but deciding (0.2)
requires the coordinates of the specific Hurwitz class in the associated
2-primary quotient.

## 4. Full endpoint and 2-adic asymptotic

Put `m=A+1`, `n=B+1`, `D=mn`.  At the square endpoint `T=D`, the columns are
the Wronskian jets of `z^i exp(jz)`.  The confluent Vandermonde formula gives

```text
|det J_D| = [product_(i=0)^(m-1) i!]^n
            product_(0<=u<v<n) (v-u)^(m^2).           (4.1)
```

Therefore

```text
v_2(det J_D)
 = n sum_(i=0)^(m-1) v_2(i!)
   +m^2 sum_(d=1)^(n-1) (n-d)v_2(d).                  (4.2)
```

Legendre's formula and summation over multiples of `2^k` yield

```text
sum_(i<m) v_2(i!) = m^2/2+O(m log m),
sum_(d<n) (n-d)v_2(d) = n^2/2+O(n log n).             (4.3)
```

Thus

```text
v_2(det J_D)
 = (n m^2 + m^2 n^2)/2
   +O(nm log m+m^2n log n),                           (4.4)
```

and the dominant term when both dimensions grow is `D^2/2`.  The endpoint
cokernel is therefore highly 2-singular; no uniform saturation assertion is
possible.  This does not by itself decide the active prefix `T<<D`, but it
is a compulsory boundary condition for any proposed asymptotic Smith law.

## 5. What is now reduced, and what remains open

The earlier finite facts

```text
(A,B,T)=(3,18,18) lift, (3,18,19) no lift,
(4,22,24) lift,       (4,22,25) no lift,
(5,26,45) lift                                          (5.1)
```

are reproduced by exact image-lattice membership.  They are examples of
the all-parameter criteria above, not the proof of those criteria.  In
particular, the last line is evidence for a possible derivative-smoothing
threshold but is not extrapolated: for `T>=D`, the coefficient map has no
nonzero kernel, so a nonzero prescribed residue cannot lift.

The remaining active theorem is now sharply stated:

```text
For A=N^(6/5), B=N^(3/5), T=N^(27/20-o(1)),
prove that functional (2.7) is divisible by 16 on the complete module
(2.3), or find an explicit dual polynomial violating it.             (5.2)
```

Equivalently, run the four-layer version of (3.1)--(3.4) symbolically using
the Stirling bands (1.5), not a full large HNF.  A proof of (5.2) would close
the affine congruence-lift gate only; coefficient height and nonorigin Roy
halo bounds would still require separate estimates.

## 6. Reproducibility

Run

```text
python computations/check_t4_exponential_jet_2primary_bockstein_recurrence.py
```

The checker verifies the unimodular finite-difference identity, the
factorial-Stirling formula, the confluent determinant and its exact 2-adic
valuation, the dual pairing and Hurwitz second-difference functional, and
representative Bockstein membership decisions.
