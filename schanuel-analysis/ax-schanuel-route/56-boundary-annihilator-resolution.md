# Boundary annihilators and the two-periodic rank profile

## 1. What changed after the cone reduction

Note 55 reduced one-center normality to the centered functions

```text
a^j s^(i-j) (1+w)^(i+j)
(exp(sw)-1)^U (exp(aw/s)-1)^V,                    (1.1)
```

with

```text
0<=i,j<=L,       0<=U,V<=2L,
B=2L+1,          M=(L+1)B.
```

The first five exact finite-field profiles reveal two separate effects.

1. Before saturation, the loss of new rows is constant on blocks of length
   `B` and grows with a two-periodic pattern.
2. The source has dimension `M^2`, so the regular block profile must be
   truncated as soon as cumulative rank reaches `M^2`.

For `L=5` this truncation happens before `T=M`.  Thus the low-degree pattern
must not be extrapolated by forcing an entire final block.

## 2. Blowing up the lower angular boundary

For a linear combination `F(w,s)` of (1.1), put

```text
w=sz,
H_-(s,z)=s^L F(sz,s).
```

For a basis element this gives

```text
a^j s^(L+i-j) (1+sz)^(i+j)
(exp(s^2 z)-1)^U (exp(az)-1)^V.                  (2.1)
```

Because `L+i-j>=0`, (2.1) is regular at `(s,z)=(0,0)`.  Write

```text
H_-(s,z)=sum_{h>=0} s^h H_h(z).
```

### THEOREM 2.1 -- BOUNDARY-BLOWUP EQUIVALENCE

The coefficientwise radial condition

```text
F(w,s) in w^T Q(a)[s,s^-1][[w]]
```

is equivalent to

```text
H_-(s,z) in z^T Q(a)[[s,z]].                     (2.2)
```

### Proof

Write `F=sum_q f_q(s)w^q`.  The angular range of `f_q` is contained in
`[-L-q,L+q]`.  Hence

```text
H_-=sum_q s^(L+q) f_q(s) z^q
```

is regular in `s`.  Its coefficient of `z^q` is zero if and only if the
Laurent polynomial `f_q` is zero.  This proves (2.2).

The same construction after interchanging the two coordinates, equivalently
using the angular coordinate `a/s`, blows up the upper angular boundary.

## 3. Four universal first-block syzygies

Let

```text
E_B=span_Q(a) { (exp(az)-1)^V : 0<=V<B }
   =span_Q(a) { exp(avz) : 0<=v<B }
```

and define the constant-coefficient operator

```text
D_B=product_{v=0}^{B-1} (partial_z-av).           (3.1)
```

The binomial change between the two displayed bases of `E_B` is invertible,
so `D_B` annihilates `E_B`.

### THEOREM 3.1 -- FIRST BOUNDARY ANNIHILATORS

For every source polynomial `P`, the first two lower-boundary layers satisfy

```text
D_B H_0=0,
D_B(H_1-LzH_0)=0.                                (3.2)
```

There are two symmetric identities at the upper angular boundary.

### Proof

In (2.1), an `s^0` term is possible only for

```text
(i,j,U)=(0,L,0).
```

Consequently `H_0` belongs to `E_B`.  The contribution of these same
columns to `H_1` is exactly `LzH_0`, from the linear term of
`(1+sz)^L`.  Every other contribution to `H_1` has

```text
L+i-j=1, U=0,
```

and therefore also belongs to `E_B`.  This proves both lower identities.
Swapping the two coordinates proves the upper identities.

If

```text
D_B=sum_{m=0}^B d_m partial_z^m
```

and `G=sum_q g_q z^q`, then each identity in (3.2) yields the recurrence

```text
sum_{m=0}^B d_m (q+m)!/q! g_(q+m)=0.             (3.3)
```

Thus (3.2) produces four independent recurrence chains beginning in radial
order `B`.  For example, when `L=1`, the extreme lower chain starts as

```text
ell_(1,-2)-3 ell_(2,-3)+3 ell_(3,-4)=0,
```

exactly matching the computed nullspace.  This proves the structural origin
of the first deficit `4`; it is not a numerical coincidence.

### THEOREM 3.2 -- SECOND-BLOCK ANNIHILATORS

Put

```text
K_2=H_2-binom(L,2)z^2H_0.
```

Then

```text
K_2 belongs to E_B+zE_B,
D_B^2 K_2=0.                                      (3.4)
```

The upper boundary gives a symmetric identity.  These are two new recurrence
chains beginning in radial order `2B`.

### Proof

A contribution to `H_2` has indices satisfying

```text
b+2p+ell=2,
b=L+i-j>=0,
```

where `p` is the power of `z` selected from
`(exp(s^2z)-1)^U` and `ell` is selected from `(1+sz)^(i+j)`.
Its polynomial power in `z` is `p+ell`.  The only solution with
`p+ell=2` is `(b,p,ell)=(0,0,2)`.  It comes from the same columns as `H_0`
and equals `binom(L,2)z^2H_0`.  Every remaining solution has
`p+ell<=1`, proving the first assertion of (3.4).

The space `E_B+zE_B` is spanned by

```text
z^epsilon exp(avz),  epsilon in {0,1}, 0<=v<B.
```

It is annihilated by
`product_v(partial_z-av)^2=D_B^2`, proving the second assertion.  Columns
with `(b,U)=(0,1)` contribute a genuine `zE_B` component, so this identity
does not reduce to the first-block identities, provided `L>=1`.

### THEOREM 3.3 -- ALL BOUNDARY-CHART CHAINS

Normalize the lower chart by the common unit

```text
T(s,z)=(1+sz)^(-L)H_-(s,z)
      =sum_{h>=0}s^h T_h(z).
```

Then

```text
T_0 belongs to E_B,
T_h belongs to Q(a)[z]_(<=h-1) E_B  for every h>=1,
D_B^h T_h=0                         for every h>=1.  (3.5)
```

The upper chart satisfies the symmetric identities.  Consequently the two
boundary charts supply four chains in block `1` and a baseline of two new
chains in every block `h>=2`.

### Proof

After normalization, a source basis element has the form

```text
s^b(1+sz)^e(exp(s^2z)-1)^U(exp(az)-1)^V,
b=L+i-j,       e=i+j-L.
```

A contribution to `T_h` selects powers `ell` and `p` satisfying

```text
b+ell+2p=h,
```

and has polynomial degree `ell+p<=h`.  Equality can occur only when
`b=p=0` and `ell=h`.  But `b=0` forces `(i,j)=(0,L)`, hence `e=0`; its
positive `ell` coefficients vanish.  Therefore the degree is at most
`h-1` for `h>=1`.  The space

```text
Q(a)[z]_(<=h-1)E_B
```

is spanned by `z^r exp(avz)` with `r<h` and `0<=v<B`, and is annihilated
by `product_v(partial_z-av)^h=D_B^h`.  This proves (3.5).

Theorem 3.2 is the `h=2` identity written before the common-unit
normalization and modulo the first-block chains.

## 4. Graded rank data through L=5

Let `h_L(q)` be the rank added by all angular rows of radial order `q`, after
all lower orders have been included.  There are

```text
B+2q
```

available angular rows at order `q`.

The exact modular RREF in

```text
tools/analyze-logproduct-stirling-hilbert.py
```

gives the following pre-saturation deficits, constant on blocks
`q=rB,...,(r+1)B-1`:

```text
r                 0   1   2   3   4   5
delta_r           0   4   6  10  12  16
3r+(r mod 2)      0   4   6  10  12  16.
```

The full-rank certificates are:

```text
L     B     M     columns=M^2     first verified full T
1     3      6          36                  6
2     5     15         225                 15
3     7     28         784                 28
4     9     45        2025                 45
5    11     66        4356                 65
```

A full-rank minor modulo `1000003` is a certificate of full rank over
`Q(a)` after setting nonzero `a=1`.  The displayed block law itself remains
finite evidence beyond the boundary-chart identities proved in Theorems 3.1--3.3.

For `L=5`, the last block has deficits

```text
16,16,16,16,16,16,16,16,16,23,141,
```

and rank increments

```text
105,107,109,111,113,115,117,119,121,116,0.
```

The last two entries are source-dimension truncation, not new regular
syzygy values.

## 5. The corrected Hilbert target

Define

```text
delta_r = 3r+(r mod 2)
        = 2 floor((3r+1)/2),
g_L(q) = B+2q-delta_floor(q/B),
G_L(T) = sum_{0<=q<T} g_L(q).                    (5.1)
```

### TARGET TWO-PERIODIC-BOUNDARY-RESOLUTION

For every `L>=1`, the centered one-center jet matrix has cumulative rank

```text
rank J_L(T)=min(M^2,G_L(T)).                      (5.2)
```

Equivalently, before saturation its row-relation module has new recurrence
generators at successive block degrees

```text
4,2,4,2,4,2,...                                  (5.3)
```

and no others.  The generating series of these proposed minimal generators
is

```text
4x+2x^2+4x^3+2x^4+...
=(4x+2x^2)/(1-x^2).                              (5.4)
```

Theorems 3.1--3.3 construct the layerwise boundary contribution
`4,2,2,2,...`.  The unexplained part is exactly two additional generators
in every odd block `3,5,7,...`.  At block `3`, quotienting the complete row
nullspace by all layerwise chart chains gives dimension two.  Exact RREF
shows that the two representatives are exchanged by `n -> -n`: one is
supported only on lower-boundary layers `h=0,...,4`, and the other only on
the corresponding upper layers.  Thus they are multi-layer boundary
couplings, not cone-vertex torsion.

The proposed generator series has the sharper decomposition

```text
4x + 2x^2/(1-x) + 2x^3/(1-x^2).                  (5.5)
```

The first two terms are Theorem 3.3; the last term is the remaining target.
The next proof task is to construct one coupled operator on each boundary in
odd blocks and prove that these generators exhaust the relation module.

## 6. Why a matrix factorization is now concrete

On the quadratic cone

```text
R=Q(a)[z_1,z_2,t]/(z_1z_2-at^2),
```

the lower and upper blowups are its two angular charts.  The two-periodic generator pattern (5.3), together with the layerwise and
coupled boundary relations, is the expected shape of a resolution governed
by a matrix factorization of the hypersurface equation.

This does not yet identify the matrices.  The required construction must:

1. lift the two identities (3.2) from each boundary chart to homogeneous
   syzygies over `R`;
2. construct the two multi-layer boundary couplings at the third block;
3. propagate those couplings through all later odd blocks and prove exactness;
4. show that no additional torsion remains at the cone vertex.

The last item is essential: chartwise recurrences alone need not control a
finite-length module supported at the vertex.

## 7. Quadratic slope supplied by the target

Let `T_L` be the first order for which `G_L(T_L)>=M^2`.  Formula (5.1)
gives

```text
T_L=M-L/4+O(1)=2L^2+(11/4)L+O(1).                (7.1)
```

One way to see this is to sum complete blocks.  At `T=rB`,

```text
G_L(rB)=B^2 r(r+1)-Br-B sum_{k=0}^{r-1} delta_k.
```

Since `sum_{k<r} delta_k=(3/2)r^2+O(r)`, solving
`G_L(T)=M^2` in the last block gives (7.1).

### REDUCTION 7.2

`TWO-PERIODIC-BOUNDARY-RESOLUTION` proves one-center full normality at a
strictly quadratic order.  It is quantitatively stronger than the slope
needed in note 54.

## 8. The pointed anchor is still separate

Full rank at `T_L` does not by itself prove that the rational boundary
functional is nonzero on `ker J_L(T_L-1)`.  The remaining pointed statement
is

### TARGET POINTED-LAST-KERNEL

For infinitely many `L` (ideally all `L`),

```text
rank [J_L(T_L-1); A_L]=rank J_L(T_L-1)+1.        (8.1)
```

The resolution sought in Section 6 should retain the terminal cokernel and
identify the class of `A_L`, rather than proving only the unpointed Hilbert
series.  This is the precise place where a determinant, theta/Jacobi
identity, or duality pairing could still enter.

## 9. Research decision

The next main-line task is now algebraic and explicit:

```text
construct the two boundary recurrence complexes
        -> glue them over the quadratic cone
        -> prove the two-periodic resolution (5.4)
        -> compute the pointed terminal class (8.1).
```

General zero estimates remain useful for robustness, but they do not replace
this sharper resolution: the exact quadratic slope and the rational anchor
are both encoded in its terminal finite-length module.
