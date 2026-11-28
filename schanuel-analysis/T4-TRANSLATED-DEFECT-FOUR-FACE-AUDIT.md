# T4 translated defect packet: the other two faces

Date: 2026-11-26

## 1. Verdict and scope

For the actual subfamily

```text
M=2, E=3, R=B=1,
```

the two translated source relations have integral colour and ordinary-jet
readouts `H_col,H_jet`.  There are two distinct ways to ask for the missing
mode-growth and Euler-order-growth faces:

1. use the literal newly added production source columns;
2. retain one common abstract relation cell `Z^2` at every translation.

The original one-step synchronized literal construction fails over `Q`
already at `q=1`, so that cutoff cannot form the requested square.  A
minimal controlled enlargement by genuine production labels is now
available: it gives a fixed-bandwidth rational mapping-cone repair and,
after clearing the fixed denominator `96`, an integral two-step complex with
`d^2=0`.  The abstract joint cell
has a better integral invariant: after all translation couplings are kept,
its all-`q` Smith form is

```text
diag(1^q,2^q).                                      (1.1)
```

Thus the joint torsion exponent is exactly two and does not accumulate to
`2^q`, although its torsion rank is `q`.  The joint map even has a fixed
bandwidth, fixed-height integral `2`-left inverse.  The abstract relation
cell is still not identified with literal production columns.  Section 5
constructs a separate literal-label repair; the two certificates must not be
conflated.

## 2. The local common relation cell

On the ordered basis `(z_0,z_1)`, the two target-face readouts are

```text
H_col=[-2 -5],       SNF(H_col)=(1,24),
      [ 4 -2]

H_jet=[ 2  2],       SNF(H_jet)=(2,2).
      [ 4  2]
```

Do not invert either matrix.  Stack them on the same abstract cell:

```text
J0=[H_col;H_jet]: Z^2 -> Z^4.                       (2.1)
```

Its six maximal minors, in lexicographic row-pair order, are

```text
24, 6, 16, 12, 16, -4.
```

Their gcd is two, while the gcd of all entries is one.  Hence

```text
SNF(J0)=(1,2),
coker(J0)=Z^2 direct-sum Z/2.                       (2.2)
```

The separate denominators `24` and `4` therefore overstate the joint local
torsion.  Equation (2.2), rather than `H_jet H_col^-1`, is the correct
integral comparison of the two target faces.

## 3. Literal mode/Euler source growth fails

Write either synchronized production square as

```text
[A C]
[B D].                                               (3.1)
```

For an old relation `z`, a new-source coefficient vector `w` would close
the square exactly when

```text
Cw=0,
Dw=-Bz.                                              (3.2)
```

For the pair `(z_0,z_1)`, put `L=[C;D]` and
`T=[0;-B(z_0,z_1)]`.  Exact labelled computation at `q=1` gives

```text
face             rank L / rank[L|T]      SNF(L)
mode/B                 6 / 8              (1,1,1,1,4,4)
Euler/R                4 / 6              (1,1,2,2).
```

The augmented Smith lists are respectively

```text
(1,1,1,1,1,2,4,4),
(1,1,1,2,2,2).                                      (3.3)
```

Therefore no nonzero linear combination of the two relations admits even a
rational lift; no finite denominator can repair (3.2).

This obstruction also has small labelled left-annihilator certificates.  In
the mode/B square, two integral rows annihilating all six new-mode columns
read `T` as

```text
[ 2 5]
[-4 2] = -H_col,                                    (3.4)
```

with determinant `24`.  Their supports are

```text
48(0,0,0)+32(0,0,1)-16(0,1,0)+(0,2,0),
64(0,0,0)+48(0,0,1)-16(0,1,0)+(0,2,1).
```

In the Euler/R square the literal rows `(0,0,2)` and `(1,0,2)` annihilate
all four new-Euler columns and read `T` as

```text
[-2 -2]
[ 4  2],                                             (3.5)
```

of determinant four.  Thus the failure is a rational image obstruction,
not a poor choice of integral basis.

## 4. Translation couplings and the all-q exponent

Order translated cells by their source shift.  The joint readout is lower
block Toeplitz of bandwidth two:

```text
J_q=Toeplitz_lower(J0,J1,J2),

J1=[ 4  8]   J2=[0  0]
   [-2  0]      [0  8]
   [-4 -2]      [2 -1]
   [-4 -4],     [-2 2].                             (4.1)
```

All later block diagonals vanish.  This follows directly from the support
of the two relations (`delta_s=0,1`) and ordinary jet cutoff `R=1`; it is
not inferred from a finite rank scan.

There is a fixed polynomial integral left inverse.  Put

```text
J(z)=J0+zJ1+z^2J2.                                  (4.2)
```

Every `2x2` minor of `J(z)` is twice an integer polynomial.  In row-pair
order `(01,02,03,12,13,23)`, call the half-minors `p_0,...,p_5`.  Exact
polynomial arithmetic gives the constant Bezout identity

```text
-936p_0+583p_1+34p_2+658p_3+658p_4+0p_5=1.         (4.3)
```

For each row pair let `E_i` select those rows.  The adjugate identity gives

```text
adj(E_i J) E_i J=det(E_i J) I=2p_i I.
```

Weighting and summing with (4.3) constructs an explicit integer polynomial
matrix `L(z)` of degree two satisfying

```text
L(z)J(z)=2I.                                        (4.4)
```

Its exact coefficientwise maximum row `l1` norm is `39838`, and its maximum
column `l1` norm is `16641`.  Passing to the causal lower-Toeplitz
truncation introduces no wraparound: the coefficient
of every output degree `<q` is the same convolution coefficient as in
(4.4).  Therefore the finite matrices satisfy

```text
L_q J_q=2I_(2q)                                     (4.5)
```

with bandwidth two and the same row/column bounds for every `q`.  Hence
every nonzero Smith factor of `J_q` divides two, with a `q`-independent
height certificate.

Modulo two, the first source column of every cell vanishes.  The second has
a unique diagonal pivot in the first colour-readout row; the only additional
odd coupling is the two-step jet block and cannot remove these pivots.  Thus

```text
rank_F2(J_q)=q.                                      (4.6)
```

Since `rank_Q(J_q)=2q`, equations (4.5)--(4.6) prove (1.1) for every `q`.
Off-diagonal translation couplings therefore preserve bounded torsion
exponent exactly, rather than forcing independent clearance of `24^q`.

## 5. Minimal controlled literal-label repair

The no-go in Section 3 is exact for the original synchronized cutoff, but it
does not persist under every bounded production-source enlargement.  Restrict
attention to genuine labels `(s,m,k)` and translation-invariant templates of
multiplier bandwidth one.  At `q=1`, the first solvable natural rectangular
pools are

```text
B face: old modes 0,1; add Euler orders 3,4,5       (12 candidates),
R face: old orders 0,1,2; add modes 2,3,4           (18 candidates).
```

Affine-solution support enumeration gives exact minima inside these pools:

```text
face   minimum columns   selected rank   selected SNF
B             9                9         (1,1,1,2,2,4,16,32,96)
R            13               13         (1,1,1,1,2,2,4,4,4,4,8,8,24).
```

For B, at most three of the twelve coefficient rows can vanish
simultaneously for both relation columns; the unique maximum forces nine
columns.  For R, three rows vanish identically and a one-parameter-pair
classification shows that at most two further rows vanish, forcing thirteen.
Thus eight and twelve columns respectively are exact no-go bounds, not search
cutoffs.

The chosen B lift has denominator `96` and local maximum row `l1` norm
`39/32`.  The chosen R lift has denominator `4` and local maximum row `l1`
norm `33/2`.  These are lifts by literal production columns, not by `J0`.

Translate both templates through cells `0,...,q-1` and take their union.
Spencer return `(s,m,k) -> (s-1,m,k-1)` forces exactly one additional boundary
label `(0,0,3)` once `q>=2`; no further transitive additions occur.  The added
source has size

```text
22                         if q=1,
15q+8                      if q>=2.                 (5.1)
```

It is a genuine Spencer subcomplex.  Mode is bounded by `4`, Euler order by
`5`, and multiplier displacement by one, so both label cutoff and source
bandwidth are independent of `q`.

Here is the all-`q` contract behind that statement.  Split the union of the
two local templates according to relative source degree `d=0,1`:

```text
U_0={(0,4),(0,5),(1,3),(1,4),(1,5),
     (2,0),(2,1),(2,2),(3,0),(3,1),(3,2),(4,0),(4,1),(4,2)},

U_1={(0,3),(0,5),(1,3),(1,4),
     (2,1),(2,2),(3,1),(3,2)}.                     (5.2)
```

Thus `|U_0|=14`, `|U_1|=8`, and `|U_0 intersect U_1|=7`.  For `q>=2`, the
unclosed translated union consequently has

```text
14+15(q-1)+8=15q+7
```

labels: `14` at source degree zero, `15` at each of the `q-1` interior
degrees, and `8` at source degree `q`.  The return of the shift-one copy of
`(0,0,4)` is `(0,0,3)`.  This label is absent only at the left boundary;
for every later shift it is already the `d=1` copy from the preceding cell.
Every other return is either old or belongs to (5.2), and `(0,0,3)` has no
return.  This proves (5.1), including the unique `q>=2` exception, without a
finite-`q` induction or scan.  The full enlarged production source, old plus
added, has size `34` at `q=1` and `21q+14` for `q>=2`.

For a face `f` in `{B,R}`, index the two columns in cell `h` by `a=0,1`.
Writing `W_f^loc` for the displayed local lift, define the global lift
literally by

```text
(W_f,q)_((r,m,k),(h,a))
   = (W_f^loc)_((r-h,m,k),a),  if r-h is 0 or 1,
   = 0,                         otherwise.          (5.3)
```

The extra row `(0,0,3)` is zero in both lifts.  Formula (5.3) is a lower
block-Toeplitz matrix with exactly the diagonal and first subdiagonal, hence
source bandwidth one.  The old relation matrix has the identical formula
with the two local relation vectors in place of `W_f^loc`; call it `Z_q`.

The production entry is

```text
Phi((t,c,j),(s,m,k))
 = 2^(mc) binom(j,t-s) m^(t-s) (k)_(j-t+s) c^(k-j+t-s), (5.4)
```

with the stated zero conventions.  It depends on `t,s` only through `t-s`,
so simultaneous translation of row and column leaves it unchanged.  Also
`0<=t-s<=j`: the B rows have `j<=1` and the R rows `j<=2`.  Therefore the
shift of a local column has no output outside the shifted local row window,
even at `h=0` or `h=q-1`.  If `I_h` and `J_h` denote the labelled row and
column translations, the local identities give, for every cell separately,

```text
P'_f,q J_h [z_0 z_1; W_f^loc]
 = I_h P'_f,1 [z_0 z_1; W_f^loc] = 0.              (5.5)
```

Summing (5.5) over `h=0,...,q-1` is exactly, not merely up to projection,

```text
P'_f,q S_f,q=0,       S_f,q=[Z_q;W_f,q],            (5.6)
```

for every integer `q>=1`.  This proves the all-`q` two-step complex and the
square-zero signed mapping cone.  No rank extrapolation from the regression
cases enters (5.6).

Exact Toeplitz row accounting sharpens the lift-height bounds.  A row can
meet at most one copy from each of the two block diagonals; a column is one
complete local lift column.  For every `q>=1`,

```text
face  denominator  max row l1  max column l1  bandwidth
B         96          47/32        33/16          1
R          4             18         85/2          1.       (5.7)
```

These are exact maxima, not only upper bounds.  For the complete attachment
`S_f,q`, the old relation block has column norms `17,9` and maximum row norm
`6` at `q=1`, respectively `8` for `q>=2`.  Since old and added label rows
are disjoint, the exact attachment ledger is

```text
face   max row l1                         max column l1
B      6 (q=1), 8 (q>=2)                 449/24
R      33/2 (q=1), 18 (q>=2)             119/2.       (5.8)
```

Multiplying the whole attachment `S_face` by `96` gives an integral complex.
Its exact maximum row/column norms are `576/1796` for B at `q=1`,
`768/1796` for B at `q>=2`, and `1584/5712` for R at `q=1`, respectively
`1728/5712` for R at `q>=2`.
The primitive relations therefore lift over `Q`; the integral theorem is for
their `96`-multiples.  This denominator distinction is essential.

On the common q=1 enlarged source the face maps have exact certificates

```text
B: rank 13, SNF (1,1,1,1,1,1,2,2,4,16,16,32,64),
R: rank 15, SNF (1,1,1,1,1,1,1,2,2,2,2,2,2,4,8).
```

The repair theorem is scoped: it is minimal inside the two stated natural
q=1 pools and remains fixed-bandwidth after Spencer closure.  It does not
claim minimality among arbitrary invented columns or identify the abstract
joint cell with the literal source.

## 6. Revised boundary

```text
joint denominator accumulation:        avoided (abstract exponent 2),
original synchronized source lift:     impossible over Q,
enlarged literal source lift:           repaired over Q,
integral attachment denominator:        96,
literal mapping-cone d^2=0:             proved,
literal source bandwidth:               1,
abstract/literal identification:         not claimed,
Gate G:                                 source-face obstruction repaired;
                                        broader T4 integration remains open.
```

The exact low-memory checkers are
`computations/t4_translated_defect_four_face.py` and
`computations/t4_literal_source_mapping_cone_repair.py`.
