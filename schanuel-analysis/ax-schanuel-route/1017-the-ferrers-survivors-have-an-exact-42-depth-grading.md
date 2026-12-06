# The Ferrers survivors have an exact `4,2` depth grading

Status: theorem for the contracted one-chart presentation, plus an exact
actual-Hermite audit in the first preterminal range.  This note separates
three notions that had been conflated: a survivor in every `H` layer, an
intrinsic branch-change corner, and a persistent propagation chain.

## 1. The global degree is the annihilator depth

For a Ferrers vertex put

```text
r(c,H)=mu(c,H)+1,
mu(c,H)=min{H,max{H-c-1,floor((H+c)/2)}}.          (1.1)
```

The actual relation is

```text
G_(c,H)=P(D)^r(c,H) [s^H](1+sz)^c T.              (1.2)
```

Thus its global relation-block degree is `r(c,H)`, not `H`, and not `c`.
At coefficient shift `q` its top radial row occurs at

```text
q+B r(c,H),                B=2L+1.                (1.3)
```

This is the grading compatible with the terminal radial cutoff and with
the old `4,2` Hilbert profile.

## 2. Exact grading of the Morse survivor

Away from the right wall, Note 1015 leaves

```text
u(H)=H-1-2 floor((H-1)/3).                        (2.1)
```

Writing the three consecutive layers as `H=3k+1,3k+2,3k+3`, direct
substitution in (1.1) gives

```text
H=3k+1: (u,r)=(k,  2k+1),
H=3k+2: (u,r)=(k+1,2k+2),
H=3k+3: (u,r)=(k+2,2k+3).                        (2.2)
```

The first line is precisely the branch-change equality

```text
H-u-1=floor((H+u)/2),                            (2.3)
```

so `H=3k+1` is intrinsically characterized: it is the unique survivor at
which the two sharp source-degree witnesses of Note 1013 exchange control.
It is therefore an intrinsic odd corner, not an artifact of the chosen
matching.

The next two survivors are not new corners.  They lie strictly on one side
of (2.3), hence are propagation representatives.  This does **not** mean
that their actual row vectors can be discarded.  They carry the persistent
baseline chain through the next global degrees.

## 3. Why the profile is exactly `4,2`

Regroup (2.2) by the global depth `r`.  For every stable odd depth
`r=2j+1` there are two one-chart survivors:

```text
propagation: (c,H)=(j+1,3j),
corner:      (c,H)=(j,  3j+1).                   (3.1)
```

For every stable even depth `r=2j+2` there is one:

```text
propagation: (c,H)=(j+1,3j+2).                   (3.2)
```

Reflection doubles these multiplicities.  Therefore the actual grading of
the contracted lower-plus-upper presentation is

```text
odd relation block:  2 x 2 = 4,
even relation block: 1 x 2 = 2.                  (3.3)
```

This proves the claimed meaning of the phrase “the other two layers are
propagation states”: they form the single baseline strand, while each
`3k+1` branch change supplies the second strand in an odd block.

The low layers `H<=3` use the exceptional matching recorded in Note 1015;
they give the initial baseline representatives.  At the right wall,
`u(H)` is capped by `L-1`; (2.2) then ceases to be intrinsic and the state
belongs to the terminal Macaulay attachment.  No wall state may be counted
as a new odd corner merely because its residue class modulo three agrees.

## 4. Comparison with actual Hermite rows

The grading calculation alone would only be a presentation count.  The
checker

```text
python tools/check-intrinsic-odd-corner-grading.py
```

instead constructs every vertex (1.2) directly in the original rational
centered Hermite row labels.  It then:

1. evaluates every column on the original Hermite matrix over `Q`;
2. computes the exact `Q`-rank of all Ferrers vertices;
3. computes the exact `Q`-rank of the one-survivor-per-layer set;
4. repeats the rank comparison after adjoining every reflected upper-chart
   column;
5. verifies that the survivor columns themselves are independent.

In the preterminal case `(L,T)=(3,27)`, which contains the first intrinsic
corner, all `162` actual lower-chart vertices have the same exact rank `65`
as the `65` survivor columns; after reflection the common exact rank is
`130`.  The checker also audits `(L,T)=(2,24)` beyond the terminal wall.
There the tempting stronger statement “raw `c=0` layers plus corners span
everything” fails: their rank is `70`, whereas the actual Ferrers span has
rank `74`.  Those four missing vectors are capped propagation states.
This is a useful counterexample to deleting propagation representatives as
vectors rather than grading them as the baseline strand.

## 5. Precise conclusion and remaining gap

Within the Ferrers presentation, the intrinsic statement is now exact:

```text
one survivor per H;
H=3k+1 is the unique branch-change/odd-corner survivor;
the other H-layers propagate the baseline;
global depth r gives lower-chart multiplicities 2,1 and two-chart 4,2.
                                                               (5.1)
```

The actual-Hermite calculations verify that no extra row dependence occurs
in the tested preterminal range.  A uniform theorem that the Ferrers
presentation maps faithfully onto the *entire* unsaturated Hermite relation
space is still the surjectivity/triangular-inverse problem of Note 1008,
Section 6.  The present result fixes its required grading and prevents the
terminal capped states from being misclassified before that comparison is
proved.
