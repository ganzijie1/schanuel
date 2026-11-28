# T4 all-order Hasse functoriality and totalization methodology

Date: 2026-11-26

## 1. Verdict

There is an exact all-order algebraic mechanism behind the second-jet
prototype.  For every matrix `A` over an integral differential ring
`(S,delta)`, define

```text
J_h(A)_(r,b)=binom(r,b) delta^(r-b)(A),
0<=b<=r<=h,                                                   (1.1)
```

and zero above the block diagonal.  Then

```text
J_h(I)=I,                  J_h(AB)=J_h(A)J_h(B).              (1.2)
```

Consequently `J_h` sends every based free chain complex to a based free
chain complex and transports every chain map and chain homotopy.  All
higher conormal/syzygy coherence is generated functorially; it need not be
guessed one jet order at a time.

If `P` is a genuine production chain complex and `C` a genuine relation
complex, the signed totalization

```text
Tot(P tensor J_h(C)),
D(p tensor c)=d_P p tensor c+(-1)^deg(p)p tensor J_h(d_C)c    (1.3)
```

is an integral chain complex.  If two adjacent production windows contain
literally the same based bulk subcomplex `B`, their relation-decorated common
bulk is `B tensor J_h(C)` and cancels as the based contractible complex
`Cone(id)`.  The contraction has coefficient norm one, independently of the
Betti numbers, Hilbert rank, and jet order.

The actual `Phi_q` label collar and its complement satisfy the required
forward-support condition for every `q,M,E`.  This is not yet the full
production-subcomplex hypothesis in the preceding paragraph: the displayed
Spencer successor is only one component of the actual signed four-face
differential.  The missing BIR/FFR statements are isolated in Sections 7--8.

## 2. Proof of Hasse functoriality

The `(r,b)` block of a product is

```text
[J_h(A)J_h(B)]_(r,b)
 =sum_(c=b)^r binom(r,c)binom(c,b)
      delta^(r-c)(A) delta^(c-b)(B).                         (2.1)
```

Use

```text
binom(r,c)binom(c,b)
 =binom(r,b)binom(r-b,c-b).                                  (2.2)
```

The Leibniz rule of order `r-b` turns (2.1) into

```text
binom(r,b)delta^(r-b)(AB)=J_h(AB)_(r,b).                     (2.3)
```

All coefficients are integers.  Therefore no divided-power denominator or
localization has entered the construction.

If a based complex has differentials `d_i` with `d_(i-1)d_i=0`, then

```text
J_h(d_(i-1))J_h(d_i)=J_h(0)=0.                              (2.4)
```

For a chain map `F`, the identity `d'F=Fd` prolongs to

```text
J_h(d')J_h(F)=J_h(F)J_h(d).                                  (2.5)
```

The same argument applies to a homotopy identity.  The second-order term
`d_1d_2''+2d_1'd_2'+d_1''d_2=0` is simply the bottom-left block of (2.4).

## 3. Filtration and what it does not prove

Filter `J_h(C_i)=direct_sum_(b=0)^h C_i` by jet level.  The diagonal blocks
of every prolonged differential are copies of `d_i`, so

```text
gr J_h(C) = direct_sum_(b=0)^h C.                            (3.1)
```

For an untruncated finite exact free complex, the finite filtration argument
therefore preserves higher acyclicity.  If `H_0(C)` is a free integral
module and the augmentation is prolonged compatibly, `H_0(J_h(C))` is a
finite filtered extension of copies of `H_0(C)` and is torsion-free as an
abelian group.

This statement is deliberately narrower than the required T4 saturation
theorem.  Actual T4 uses degree-truncated polynomial lattices, localized
monic bases, relation normal forms and finite face projections.  Derivatives
can leave a raw truncation, and intersection of a saturated infinite module
with a non-strict finite window need not remain saturated.  Thus (3.1) does
not prove BIR strictness, finite-window Smith control, or a cyclic consumer.

## 4. Signed tensor totalization

Let `P` and `C` be homological complexes.  Applying (1.3) twice gives

```text
D^2(p tensor c)
 =d_P^2p tensor c
  +((-1)^(deg p-1)+(-1)^deg p)d_Pp tensor d_Cc
  +p tensor d_C^2c
 =0.                                                         (4.1)
```

The middle cancellation is the reason for the sign.  The checker includes a
two-term bicomplex where replacing the minus sign by a plus sign gives a
nonzero residual matrix.

No assertion about an actual endpoint follows merely by writing (4.1).  One
must still show that the chosen finite modules and all face maps are the
actual production and relation modules, with their original integral bases.

## 5. Based common-bulk cancellation

Suppose adjacent production complexes admit based decompositions

```text
P_q     =B_q direct-sum F_q,
P_(q+1) =B_q direct-sum F_(q+1),                             (5.1)
```

where the differential on `B_q` and its inclusions are literally identical,
not merely isomorphic over `Q`.  Tensoring (5.1) with `J_h(C)` retains the
same based summand

```text
N_q=B_q tensor J_h(C).                                      (5.2)
```

The adjacent mapping cone splits off `Cone(id_(N_q))`.  In the convention

```text
Cone(id)_n=N_(n-1) direct-sum N_n,
D(a,b)=(-da,a+db),                                          (5.3)
```

the homotopy

```text
H(a,b)=(b,0)                                                (5.4)
```

satisfies `DH+HD=id`.  It is integral, based and has `1`-norm one.  Hence:

```text
common bulk Betti count       does not enter column height;
common bulk Hilbert rank      does not enter Smith height;
common bulk jet multiplicity  does not enter contraction height.             (5.5)
```

This is the precise mechanism behind “no Hilbert-rank multiplier.”  It
depends on literal based equality in (5.1).  A rational isomorphism or two
matrices with the same rank does not supply (5.4).

## 6. All-window support decomposition

For the actual production labels

```text
L_q={(s,m,k):0<=s<=q,0<=m<M,0<=k<E},                        (6.1)
```

the displayed Spencer successor is

```text
(s,m,k)->(s-1,m,k-1),       coefficient -sk.                 (6.2)
```

It preserves `s-k`.  The forward collar generated by the new `s=q+1` layer
and its common part are separated from the remaining common bulk by

```text
collar: s-k>=q+2-E,
bulk:   s-k< q+2-E.                                         (6.3)
```

Both sets are forward closed under (6.2), for every `q,M,E`.  Their exact
cardinalities are those proved in `T4-ALL-Q-SECOND-JET-COLLAR-AUDIT.md`.
Tensoring a literal common production column with any of the `(h+1)`-jet
relation columns preserves literal equality at every order.

However, (6.2) is an operator-support arrow, not by itself a complete chain
differential: iterating it need not square to zero.  Therefore (6.3) proves
the support condition needed for (5.1), but not that the actual full signed
four-face differential restricts to the two displayed pieces.

## 7. Exact BIR/saturation proposition still required

For a fixed relation prime `p`, the following single theorem would close the
integral relation side of the all-order construction.

> **BIR-Hasse strictness target.**  After one fixed localization `S`, choose
> a finite based monic free resolution `C_rel` and global normal-form bases
> such that, for every sufficiently large Roy window and every `0<=a<=h_N`,
> all coefficient matrices `delta^a(d_i)` have forward-closed finite support.
> The induced finite `J_(h_N)(C_rel)` is a strict based complex, its positive
> homology vanishes after the prescribed saturation, its augmented `H_0` is
> the actual saturated relation quotient, and its residual integral homology
> is killed by the already budgeted `D_p^(L_p(N))`.

This target has four independent clauses:

1. one global basis works for all derivative orders and adjacent windows;
2. truncation is strict, rather than exact only after taking an infinite
   complex or associated graded;
3. saturation and the evaluation augmentation commute with prolongation;
4. the endpoint torsion is consumed on the same original lattice, with no
   localized denominator inserted into the Smith ledger.

Hasse functoriality proves square-zero once these modules exist.  It proves
none of the four clauses automatically.

## 8. Exact FFR/all-window proposition still required

The production/four-face side reduces to the following statement.

> **FFR-Hasse adjacent target.**  In the actual signed multiplier/jet/mode/
> colour production complex, enlarge every changed layer by the simultaneous
> forward collar of all four face components.  For every sufficiently large
> window this yields a based direct sum (5.1), the common summand is literally
> identical in adjacent global bases, and after tensoring with
> `J_(h_N)(C_rel)` the residual face complex preserves the primitive constant,
> evaluation augmentation, BIR cyclic consumer and actual T2 pullback metric.

The current work proves only:

```text
all-order relation coherence                   exact;
signed abstract tensor totalization            exact;
one Spencer-component support collar           exact for all q;
common based Cone(id) contraction               exact conditionally.
```

It does not yet prove simultaneous closure under the other three face
components, the direct-sum assertion for the actual differential, or the
same-object cyclic and metric consumers.

## 9. Joint-growth height consequence

For fixed relation data, the prolonged relation columns satisfy

```text
log H_(J_h(C_rel))
 =O_p(h log(M+1)+h+log(h+1)).                              (9.1)
```

The actual production columns satisfy the bound from
`T4-JOINT-GROWTH-HEIGHT-LEDGER.md`.  A column of the signed totalization has
at most the production and relation components in separate row blocks, so

```text
H_Tot <= H_production+H_relation+H_face.                     (9.2)
```

With the canonical parameters, the logarithm of (9.2) has exponent
`32/25<u=27/20`.  Tensor endpoint columns multiply one production norm by
one relation norm, which adds their logarithmic heights and has the same
power bound.

The exact common cone (5.3) contributes norm one regardless of its size.
Residual face cardinality still cannot be multiplied into a determinant or
Gram bound: the raw Hadamard costs are supercritical.  BIR controls finite
torsion, while the FFR primitive quotient and actual T2 leverage must control
the archimedean metric.  These are different consumers.

## 10. Methodological asset

The reusable workflow is

```text
differentiate the complete resolution, not its generators
 -> package all orders as the functor J_h
 -> prove finite-window strictness separately
 -> totalize production and relation complexes with Koszul signs
 -> identify a literal common based subcomplex
 -> split Cone(id) before any Smith, determinant or Gram estimate
 -> charge only the residual faces to BIR and the primitive metric.           (10.1)
```

This separates formal coherence, integral saturation, support closure,
finite torsion and archimedean metric into five auditable obligations.  A
proof of one cannot be used as evidence for another.

## 11. Low-memory checker

Run

```text
python computations/t4_hasse_totalization_methodology.py
```

It checks Hasse functoriality through order six, all-order Koszul coherence
through order eight, signed and unsigned two-term totalizations, the norm-one
integral contraction of `Cone(id)`, and collar/bulk forward closure on 216
parameter boxes.  It explicitly emits

```text
actual_four_face_subcomplex_verified=False,
integral_saturation_after_truncation_verified=False,
bir_consumer_verified=False,
ffr_same_metric_verified=False,
HASSE_TOTALIZATION_METHODOLOGY=PASS.
```
