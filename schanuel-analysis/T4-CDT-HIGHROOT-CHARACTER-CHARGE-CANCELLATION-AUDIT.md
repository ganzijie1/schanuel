# CDT high-root character and trace charge-cancellation audit

## 0. Scope and result

This note sharpens the high-root question left open in
`T4-CDT-LOG2-LOG3-ADAPTATION-AUDIT.md` for

```text
(r,s) = (2660,4216).
```

It asks whether a rational character weighting or an intermediate-field trace
can kill every non-principal logarithmic `R4` residue while retaining the
principal charge.  On the canonical Kummer orbit/residue module the answer is
**no**.

The point is representation-theoretic and does not depend on a numerical
search through the `11214560` radical labels.  A rational scalar descent is
the invariant line in a transitive permutation module.  Its weights are
constant.  A rational one-dimensional character weighting has weights
`+1` or `-1`, never zero.  An intermediate trace has weight one on a subgroup
orbit.  None has the support consisting only of the principal embedding.

This is a no-go for the canonical Kummer character module.  It does not rule
out a genuinely different local system in which distinct tagged residues are
identified by an additional geometric relation before descent.

## 1. Kummer orbit abstraction

Put

```text
u = 2^(1/r),       v = 3^(1/s),
a = (u+1)/(u-1),  b = (v+1)/(v-1).
```

After adjoining the required roots of unity, the formal Kummer labels are

```text
Omega = C_r x C_s,
(k,l): (u,v) |-> (zeta_r^k u, zeta_s^l v).
```

For the present pair,

```text
r = 2^2*5*7*19,
s = 2^3*17*31,
gcd(r,s) = 4,
lcm(r,s) = 2803640,
|Omega| = rs = 11214560.
```

The use of `Omega` here is deliberately canonical/formal.  A cyclotomic base
can reduce an effective Kummer degree (for example because it already contains
some radicals).  Replacing `Omega` by any actual nontrivial transitive Galois
orbit does not change the module lemma below.

Tag one nonzero logarithmic residue direction at every conjugate summand and
write

```text
M_res = direct_sum_{g in Omega} Q e_g.
```

This is the regular permutation module before coincident points in the
`y`-plane are pushed together.  The principal charge is `e_1`.  A weighting is

```text
w = sum_g w_g e_g.
```

Killing every non-principal tagged residue while retaining the target is
exactly

```text
w_1 != 0,       w_g = 0 for every g != 1.                 (1.1)
```

Thus its solution space is the line `Q e_1`.

## 2. Rational descent versus principal support

Let a transitive Galois group `G` act on the orbit.  A scalar object descended
to `Q` must satisfy `h w=w` for every `h in G`.  Transitivity gives

```text
w_g = c for every g.                                      (2.1)
```

The invariant line is therefore the full trace

```text
Q * sum_g e_g.
```

For an orbit of size greater than one, (1.1) and (2.1) imply simultaneously
`c!=0` and `c=0`.  Hence they are incompatible.  Equivalently, the only
principal-supported vector is not rationally invariant:

```text
h e_1 = e_h != e_1             (h != 1).
```

This proves the canonical rational-descent no-go without assuming that the
formal label group is exactly the full arithmetic Galois group.

## 3. Rational character weightings

A one-dimensional rational character of a finite group has image in the
finite subgroups of `Q^x`, hence image contained in `{+1,-1}`.  On
`C_r x C_s`, because both `r` and `s` are even, the four possibilities are

```text
chi_00(k,l) = 1,
chi_10(k,l) = (-1)^k,
chi_01(k,l) = (-1)^l,
chi_11(k,l) = (-1)^(k+l).
```

Every coefficient is nonzero.  Consequently a character eigenvector

```text
v_chi = sum_(k,l) chi(k,l)e_(k,l)
```

retains every tagged logarithmic charge, changing only its sign.  It cannot
satisfy (1.1).

There is a second, independent obstruction.  For nontrivial `chi`, `v_chi` is
an eigenvector rather than an invariant vector, so it is not a rational scalar
descent.  It is a character-valued component.  Multiplying it by an
anti-invariant algebraic coefficient may manufacture an invariant tensor, but
does not remove any of its non-principal residue support.

The explicit bad label used in the preceding audit is

```text
(k,l) = (r/4,s/2) = (665,2108),
u |-> i u,       v |-> -v.
```

The four rational characters there have values

```text
(+1,-1,+1,-1),
```

so none cancels the two bounded `R4` punctures already exhibited at that
conjugate.

More general rational irreducible representations do not help with scalar
descent.  Fourier inversion can isolate `e_1` only by combining all complex
characters; the resulting delta vector is again not Galois invariant.

## 4. Intermediate-subfield traces

Let `H` be the subgroup tracing from a Kummer field `K` to an intermediate
field `F=K^H`.  The trace of the principal summand has residue vector

```text
Tr_{K/F}(e_1) = sum_{h in H} e_h.                          (4.1)
```

If `H` is nontrivial, (4.1) contains a non-principal tagged charge with the
same sign and cannot satisfy (1.1).  If `H={1}`, it isolates the principal
embedding but performs no descent.  Tracing onward from `F` to `Q` restores
all cosets and gives the full invariant trace.

The common quotient of the two displayed cyclic label groups has order at
most `gcd(r,s)=4`; this permits quadratic/quartic intermediate character
components, but it does not alter the support statement.  A subgroup trace
uses nonnegative multiplicities, while a character component has nonzero
weights on the whole orbit.

Therefore no tower of ordinary intermediate traces yields both:

```text
rational scalar coefficients;
principal charge retained and every non-principal tagged charge zero.
```

## 5. What geometric cancellation would have to add

The canonical module remembers the source summand of every residue.  Pushing
to the common `y`-line can identify two tagged punctures only if their exact
algebraic `R4` roots coincide.  Opposite character signs could then cancel
after pushforward, but only if all three conditions hold:

1. the puncture values coincide exactly, not merely approximately;
2. the local logarithmic coefficients agree up to the required sign;
3. this pairing covers every non-principal orbit while leaving the principal
   charge unpaired.

No such equivariant pairing is supplied by the CDT local system.  The sample
`(665,2108)` has nonzero connection product and bounded isolated numerical
punctures, so the existing full trace definitely contains unwanted charge.
The module theorem proves that character signs or intermediate traces alone
cannot create the missing pairing.  An exact global collision classification
for all `R4` roots would be a stronger geometric theorem, not a consequence of
Kummer character theory.

## 6. Denominator, discriminant, and slope audit

The normalized idempotent for a character of a finite orbit has the form

```text
e_chi = (1/|Omega|) sum_g chi(g)^(-1) g.
```

For the formal full label group its coarse denominator is

```text
|Omega| = 11214560,       log |Omega| = 16.2327234919... .
```

A sign projector can be factored through its index-two quotient and then has
projector denominator `2`, but the averaging over the kernel still has full
non-principal support.  Fourier isolation of `e_1` has denominator
`11214560`, requires roots of unity of order

```text
lcm(r,s)=2803640,
phi(lcm(r,s))=829440,
```

and does not descend to a rational scalar.

For reference, the polynomial discriminants of the two pure radical
presentations are

```text
|disc(X^r-2)| = r^r 2^(r-1),
|disc(X^s-3)| = s^s 3^(s-1).
```

Their logarithms are respectively

```text
22820.0548818...,
39820.0938491... .
```

These are presentation discriminants, not claims about the exact field
discriminants: integral-basis indices may reduce them.  Under the optimistic
linearly-disjoint degree-`rs` bookkeeping, the associated polynomial
root-discriminant log bound is

```text
(1/r)log|disc(X^r-2)| + (1/s)log|disc(X^s-3)|
= 18.0239617979... .
```

The published near-diagonal analytic certificate has only

```text
L                         = 4.79837381276...,
tau                       = 4.253826824847...,
numerator/17              = 0.543009133709...,
L - tau - numerator/17    = 0.001537854203... .
```

A fixed projector denominator by itself is a fixed-height factor and must not
automatically be subtracted from an asymptotic per-order slope.  Conversely,
there is no available algebraic-parameter CDT theorem proving that the large
field/discriminant and integral-basis costs contribute zero slope.  Therefore
the correct budget status is:

```text
existing rational odd-integral CDT budget: positive by 0.0015378...;
high-root algebraic character/field budget: not supplied;
canonical character cancellation: impossible before that budget is reached.
```

## 7. Exact no-go statement

**Canonical Kummer charge lemma.**  Let `Omega` be a nontrivial transitive
Galois orbit and let `M_res=Q[Omega]` be its tagged logarithmic residue module.
There is no vector which simultaneously

```text
(i) is Galois invariant (rational scalar descent),
(ii) has nonzero coefficient at the principal label,
(iii) has zero coefficient at every non-principal label.
```

Moreover, no rational one-dimensional character vector satisfies (iii), and
no nontrivial intermediate trace of the principal label satisfies (iii).

Applied to `(2660,4216)`, this closes the proposed **canonical** character and
subfield-trace escape.  It leaves open only a new geometric quotient/local
system proving exact residue pairings, or a place-asymmetric theorem which
does not require rational scalar trace descent.

## 8. Machine-readable status

```text
HIGH_ROOT_PAIR: (2660,4216)
FORMAL_KUMMER_LABEL_ORDER: 11214560
RATIONAL_ONE_DIMENSIONAL_CHARACTERS: 4
NONTRIVIAL_RATIONAL_CHARACTER_IS_SCALAR_DESCENT: FALSE
RATIONAL_CHARACTER_KILLS_NONPRINCIPAL_TAGGED_RESIDUES: FALSE
NONTRIVIAL_INTERMEDIATE_TRACE_KILLS_NONPRINCIPAL_TAGGED_RESIDUES: FALSE
PRINCIPAL_DELTA_IS_GALOIS_INVARIANT: FALSE
CANONICAL_KUMMER_CHARACTER_CANCELLATION: IMPOSSIBLE
EXACT_GEOMETRIC_R4_COLLISION_PAIRING: NOT_SUPPLIED
HIGH_ROOT_ALGEBRAIC_CDT_SLOPE_THEOREM: OPEN
LOG2_LOG3_IRRATIONALITY_PROVED: FALSE
SCHANUEL_PROVED: FALSE
```

## 9. Reproduction

Run

```text
python computations/check_t4_cdt_highroot_character_charge.py
```

The checker uses formulas rather than materializing the `11214560`-element
orbit.

