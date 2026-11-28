# Lambert-edge exact-jet colour refinement no-go

## 0. Verdict

The present affine-box Roy-short module does not force escape immediately
after the Lambert--W Cauchy boundary.  In fact it admits equally legitimate
outputs whose common origin contact is asymptotically larger than
`U/log U` by an unbounded factor.

Let

```text
C_X={0,...,X}^n,              X=exp(Delta+o(Delta)),
n=(A+1)(B+1),
J_k(c)=(D^kP_c)(0,1),
D=partial_Z+W partial_W.
```

The Waldschmidt affine-box argument supplies a colouring of `C_X` by at
most `B_an` analytic cells such that two points of one cell have a
Roy-small difference, with

```text
log B_an=O(U^2).                                      (0.1)
```

Refine this colouring by the exact integer values `J_k(c)` for any finite
set `I` of jet levels.  One refined fibre has affine dimension at least

```text
n-[log B_an+sum_(k in I) log(1+X L_k)]/log(X+1),     (0.2)
L_k=||row_k(J)||_1
   <=n max(1,k)^A max(1,B)^k.                        (0.3)
```

Every difference in this fibre is an actual integral polynomial in the
same coefficient box, is Roy-small for the same reason as in the original
proof, and has `J_k=0` for all `k in I`.  This is a deterministic
refinement theorem; it assumes no random general position.

For the active tuple

```text
A=N^(6/5+o(1)), B=N^(3/5+o(1)), Delta=N^(1+o(1)),
U=N^(27/20+o(1)), r=N^(3/5+o(1)), n=N^(9/5+o(1)),  (0.4)
```

take `I=[K_C+1,K_C+w]`, where

```text
K_C=U/W(U/(eR))+O(1),       w=O(r polylog N).        (0.5)
```

Cauchy integrality already kills rows through `K_C` on every analytic
difference.  The added codimension in (0.2) is only

```text
O(w K_C log N/Delta)=N^(19/20+o(1)),                (0.6)
```

strictly below the existing analytic loss

```text
C_short=O(U^2/Delta)=N^(17/10+o(1)).                (0.7)
```

Thus there is a legal near-full-dimensional Roy-short output `S_w` with

```text
S_w subset ker J_[0,K_C+w+1),
nu_min(S_w)>K_C+w.                                  (0.8)
```

This strictly refutes a universal
`nu_min<=K_C+O(r polylog N)` theorem for outputs of the current module.

There is a stronger asymptotic no-go which preserves the original
`O(C_short)` codimension, not merely `n-o(n)`.  Put

```text
M=floor((U/log U) log log N).                        (0.9)
```

Refine by every row from `K_C+1` through `M`.  The new colour entropy is

```text
O(M^2 log N+A M log M+M Delta)
 =o(U^2).                                           (0.10)
```

Together with (0.1), this still leaves affine dimension
`n-O(U^2/Delta)=n-O(C_short)`.  But

```text
M/(U/log U)=log log N+o(1) -> infinity.             (0.11)
```

Hence even the weaker assertion `nu_min=O(U/log U)` is false uniformly
over legal affine-box Roy-short outputs.

This does **not** prove that a particular previously selected analytic
fibre has late first variation.  If `S_short` denotes one fixed fibre whose
selection data were retained, its exact order remains computable in
principle and may escape early.  What is refuted is any derivation from the
current module's proved hypotheses or from an unspecified choice of a
largest fibre.  A positive result must prescribe an anti-concentrated
selection rule and prove that rule retains Roy smallness; it cannot be an
existence-only pigeonhole theorem.

```text
UNIVERSAL LAMBERT-EDGE JET ESCAPE FOR AFFINE-BOX OUTPUTS: FALSE
UNIVERSAL nu_min=O(U/log U) FOR AFFINE-BOX OUTPUTS:       FALSE
EXACT-JET REFINEMENT USES ACTUAL INTEGER COEFFICIENTS:    TRUE
COEFFICIENT HEIGHT AND ROY SMALLNESS PRESERVED:           TRUE
REFINED FIBRE CODIMENSION O(C_short):                     PROVED
ONE FIXED RECORDED ORIGINAL FIBRE ESCAPES EARLY:          OPEN
RANDOM/INVERSE-LITTLEWOOD--OFFORD INPUT PRESENT:          FALSE
SCHANUEL ENDPOINT:                                        OPEN
```

## 1. Exact refinement lemma

Let `c:C_X -> Q` be any colouring with at most `B_an` colours.  For each
integer row `a_k in Z^n`, define

```text
L_k=||a_k||_1.
```

On `C_X`, the integer `a_k x` lies in an interval of length at most
`X L_k`; it therefore takes at most `1+X L_k` values.  The combined map

```text
x |-> (c(x),(a_k x)_(k in I))                       (1.1)
```

has at most

```text
Q_I=B_an product_(k in I)(1+X L_k)                 (1.2)
```

fibres.  A largest fibre `F_I` has

```text
|F_I| >=(X+1)^n/Q_I.                                (1.3)
```

If a subset of `C_X` has rational affine dimension `d`, some projection
onto `d` coordinate axes is injective on its affine hull.  It consequently
has at most `(X+1)^d` points.  Applying this to (1.3) gives

```text
dim aff_Q(F_I)
 >=n-log Q_I/log(X+1),                              (1.4)
```

with the right side rounded down if desired.  For any base point `x_0` in
the fibre, the difference span

```text
S_I=span_Q{x-x_0:x in F_I}                          (1.5)
```

has exactly this affine dimension and is killed by every `a_k`, `k in I`.
When `c` is the actual analytic-cell colouring, all integral generators
`x-x_0` are Roy-small and have coefficient sup norm at most `X`.

This proof also shows why adding exact jet colours is different from an
inhomogeneous prescribed-coset problem: it asks only that the fibre select
some integer jet tuple.  Differences automatically land in the zero
homogeneous jet class.

## 2. Literal exponential-jet range

For the ordinary coefficient basis `Z^iW^j`,

```text
J_k[i,j]=(k)_i j^(k-i),                              (2.1)
```

with the usual zero convention when `i>k`.  Therefore

```text
|J_k[i,j]|
 <=max(1,k)^A max(1,B)^k,                           (2.2)
```

and summing over the `n` columns proves (0.3).  Consequently

```text
log(1+X L_k)
 <=Delta+log(2n)+A log max(2,k)+k log max(2,B).     (2.3)
```

No determinant, asymptotic Smith assumption, or probabilistic model enters
this estimate.  It is a direct range count in the actual integer lattice.

## 3. The Lambert window

Let the analytic-cell difference bound be `exp(-U+B_N)` on the radius
`R`, and define the last forced Cauchy row by

```text
K_C=max{k:log(k!)-k log R-U+B_N<0}.                 (3.1)
```

All analytic-cell differences have zero integer jets through `K_C`.  It is
therefore enough to add exact colours only for the following `w` rows.
Using (2.3), `K_C=N^(27/20+o(1))`, and `w=N^(3/5+o(1))` gives

```text
sum_(k=K_C+1)^(K_C+w) log(1+X L_k)
 =O(w K_C log N)=N^(39/20+o(1)).                   (3.2)
```

Division by `log(X+1)=N^(1+o(1))` proves (0.6).  Since
`19/20<17/10<9/5`, the refinement is negligible both relative to the
existing analytic codimension and to ambient dimension.  In particular
`S_w` is nonzero and (0.8) is an exact statement, not just a count of
coefficient points.

## 4. Supercritical contact family

For all rows through `M`, summing (2.3) gives

```text
O(M Delta+M log n+A M log M+M^2 log B).             (4.1)
```

With (0.4) and (0.9), the four terms have respective sizes, up to powers
of `log log N`, at most

```text
N^(47/20)/log N,
N^(27/20),
N^(51/20),
N^(27/10)/log N.                                    (4.2)
```

Every term is `o(U^2)=o(N^(27/10+o(1)))` except the pre-existing analytic
colour entropy itself, which is `O(U^2)`.  Formula (1.4) now gives a
nonzero span of dimension `n-O(U^2/Delta)=n-O(C_short)` killed through row
`M`.

The factor `log log N` is not asserted optimal.  Any multiplier
`L_N -> infinity` with `L_N=o(sqrt(log N))` has the same property, because
the quadratic jet-colour cost is `O(U^2 L_N^2/log N)=o(U^2)`.  One
unbounded multiplier is enough for the no-go.

## 5. Why the proposed extra tools do not reverse the theorem

### Discrete Wronskians and Pade--Stepanov

The full exponential system has nonzero Wronskian, so no nonzero element
can vanish through all `n` rows.  The constructed contact length
`M=o(n)` is far below that ceiling.  Hermite--Pade perfectness identifies
terminal one-dimensional kernels; it does not forbid a high-dimensional
prefix kernel.  Stepanov multiplication likewise supplies lower bounds on
possible multiplicity only after additional nonvanishing data, absent here.

### Successive minima

The refined fibre explicitly constructs a large collection of bounded
integral vectors inside the deep jet kernel.  Hence an average or early
successive-minimum estimate cannot imply escape.  A last-minimum theorem
for the complete kernel is irrelevant: the affine-box consumer needs only
a large subspace, and may remain inside its easy directions.

### Random and inverse Littlewood--Offord

For independent random coefficients, early jet variation is plausible.
The selected points here are conditioned on one exponentially rare
analytic cell and then on an exact jet tuple.  There is no independence,
atom bound, or small-ball hypothesis left to which Littlewood--Offord can
be applied.  The exact fibre is a worst-case concentration witness.  An
inverse theorem would merely describe the additive structure intentionally
created by (1.1); it would not exclude it.

The viable replacement is therefore a new **selection theorem**, not a
stronger analysis of an arbitrary occupied fibre:

```text
AntiConcentratedRoySelection:
  choose one Roy-small difference family by a declared rule and prove that
  its projection to J_[K_C+1,K_C+w] is nonconstant, while retaining the
  same height and analytic estimates.                              (5.1)
```

Existence of some large analytic fibre cannot prove (5.1), because the
refined fibres above are equally large at exponent scale and have exactly
constant projection.

## 6. Reproduction

Run

```powershell
python schanuel-analysis/computations/check_t4_lambert_edge_exact_jet_colour_refinement.py
```

The checker verifies the literal jet rows and their range bound, the exact
finite colour-refinement construction and affine-dimension lemma, the
active rational-exponent ledger, and the supercritical ratio in (0.11).
