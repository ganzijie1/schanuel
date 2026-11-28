# T4 varying-(q,T) rational edge correspondence audit

## 0. Outcome

The first adjacent pair in the existing positive-edge table admits an exact
rank-one rational edge correspondence satisfying the finite, single-prime
proxies of `RE-1`--`RE-5`.  The pair is

```text
source: (q,T,B,p)=(9,22,6,2),
target: (q,T,B,p)=(8,27,7,2).                       (0.1)
```

The natural Mahler/Newton prefix map and all six possible Newton offset
embeddings fail strict terminal transport.  A presentation-adapted rank-one
map succeeds:

```text
A=e_9 e_11^t.                                       (0.2)
```

If `X_9` and `X_8` are the source and target edge presentation matrices,
then

```text
C=X_8^(-1) A X_9                                   (0.3)
```

is unexpectedly integral and has ten nonzero entries.  Thus

```text
A X_9=X_8 C                                         (0.4)
```

is an exact chain map.  It sends the source marked cycle `e_11` to the
target marked cycle `e_9` and pulls the target marked character back to the
source marked character.

In HNF presentation coordinates the primitive denominator is one.  In both
monomial and Newton/Mahler coefficient coordinates, the common final
primitive denominator of the two chain degrees is

```text
D_cons=192=2^6*3.                                   (0.5)
```

This is a finite proxy construction, not a uniform REMBT tower and not a
proof of Schanuel's conjecture.

## 1. Edge presentations

For a tuple `(q,T,B)` put

```text
S(q,T,B)=W(q,T,B)/W(q,T,B+1).                       (1.1)
```

Choose exact HNF bases for the two `W` lattices.  Their inclusion matrix
`X` gives the two-term free presentation

```text
Z^T --X--> Z^T -> S -> 0.                           (1.2)
```

For (0.1), exact Smith forms are

```text
S_source,(2) congruent (Z/2)^7,
S_target,(2) congruent (Z/2)^8.                     (1.3)
```

The previously constructed terminal characters are especially simple in
these HNF coordinates:

```text
w_source=e_11^t,       w_target=e_9^t mod 2.         (1.4)
```

The corresponding coordinate cycles `e_11` and `e_9` are nonzero because
their pairing with the respective character is one.

## 2. Natural Newton/Mahler maps fail

Let `M_n` be the unit lower-triangular matrix whose `j`-th column is the
monomial expansion of the falling factorial `(x)_j`.  The Newton offset
embedding is

```text
F_r=M_27 S_r M_22^(-1),   0<=r<=5,                  (2.1)
```

where `S_r` sends Newton coefficient `j` to coefficient `j+r`.  The case
`r=0` is ordinary degree inclusion; it is also the Mahler-prefix inclusion,
because the factorial diagonal cancels on a prefix.

For `r=0`, both upper and lower lattice-coordinate matrices are integral and
satisfy the chain equation.  Nevertheless,

```text
w_target A_0=48 e_9^t,                              (2.2)
```

which is zero modulo two, whereas `w_source=e_11^t`.  Removing primitive
content gives `e_9^t`, not the source terminal mark.

For offsets `r=1,...,5`, the terminal pullback contents are respectively

```text
192, 192, 384, 384, 384.                            (2.3)
```

Every actual pullback is again zero modulo two.  Hence none of the six
Newton/Mahler embeddings satisfies strict marked transport.

## 3. Rank-one marked correspondence

Define `A` by (0.2).  Then, integrally,

```text
A e_11=e_9,
w_target A=w_source.                                (3.1)
```

Exact inversion in (0.3) gives an integer matrix `C`, and direct
multiplication proves (0.4).  Therefore `(C,A)` is a chain correspondence
between the two free edge presentations.

Modulo two, the induced map on cokernels has rank one:

```text
rank_F2([X_8 A])-rank_F2(X_8)=1.                    (3.2)
```

It is nonzero precisely on the selected marked line.  It is not a full
surjection from the seven-dimensional source edge onto the eight-dimensional
target edge; `RE-2` requires strict transport of the mark, not full edge
surjectivity.

The construction is HNF-presentation-adapted.  It is explicit, but it is not
natural under arbitrary changes of edge basis.

## 4. RE-1--RE-5 ledger for this pair

### RE-1: rational chain correspondence

Passed for the finite pair, more strongly over the integral HNF
presentations, by (0.4).

### RE-2: strict marked cycles

Passed for `e_source=e_11`, `e_target=e_9` by (3.1).  The dual terminal
characters are also strictly compatible.

### RE-3: saturation and Tor

At the selected `p=2` specialization, both edge groups are elementary.  The
marked order-two subgroups are direct summands and hence saturated in the
finite 2-primary groups.  The induced map on

```text
Tor_1(S_source,F_2)=ker(X_9 mod 2)
 -> Tor_1(S_target,F_2)=ker(X_8 mod 2)               (4.1)
```

has rank one, exactly matching the marked cokernel image.  Thus the marked
line survives the Tor comparison in this example.  Uniform specialization
control is not proved.

### RE-4: marked higher-Fitting shift

For `G=(Z/2)^d` and any nonzero mark `e`,

```text
Ann(e)=(2)=Fitt_0(G):Fitt_1(G),                     (4.2)
G/<e> congruent (Z/2)^(d-1).                        (4.3)
```

Hence the full one-step Fitting staircase shift holds at both ends of this
finite correspondence.  No all-specialization theorem is inferred.

### RE-5: primitive denominator owner

Conjugating both chain degrees from HNF lattice coordinates back to monomial
coefficients gives common primitive denominator `192`.  Conjugating further
to falling-factorial or Mahler coordinates gives the same primitive
denominator.  The two matrices each have 286 nonzero coefficient entries,
but primitive clearing is charged once to the common consumer, not once per
entry.

The fixed finite cost `log 192` has power exponent zero.  Composition across
an unbounded tower could multiply denominators; no cancellation or once-paid
theorem is provided here.

## 5. Exact boundary

This audit proves existence of one presentation-dependent varying-`(q,T,B)`
marked correspondence.  It does not provide:

1. a canonical Newton/Mahler formula for the successful rank-one projector;
2. compatible correspondences for an unbounded sequence of tuples;
3. uniform Tor and Fitting control at every specialization;
4. a bound for the primitive denominator after composing the tower;
5. the analytic `RE-6`--`RE-8` attachment.

The natural Newton maps fail before these later issues.  The rank-one map
shows that the finite algebraic obstruction is not absolute, while its
presentation dependence isolates the remaining uniformity problem.

## 6. Status

```text
MINIMAL_AUDITED_PAIR: q9_T22_B6_to_q8_T27_B7_at_p2
NEWTON_MAHLER_PREFIX_STRICT_MARK: FALSE
ALL_SIX_NEWTON_OFFSETS_STRICT_MARK: FALSE
FINITE_RE1_CHAIN_CORRESPONDENCE: PROVED
FINITE_RE2_STRICT_MARKED_CYCLES: PROVED
FINITE_RE3_MARKED_TOR_CONTROL_AT_p2: PROVED
FINITE_RE4_FULL_MARKED_FITTING_SHIFT_AT_p2: PROVED
FINITE_RE5_PRIMITIVE_DENOMINATOR: 192
UNIFORM_RE1_RE5_TOWER: OPEN
SCHANUEL_PROVED: FALSE
```

## 7. Reproduction

```powershell
python computations/check_t4_varying_qt_rational_edge_correspondence.py
```
