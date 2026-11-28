# Transporting the literal extension to the `a=3` consumer core

Date: 2026-11-26

## Verdict

The canonical exact sequence

```text
0 -> K -> L -> P -> 0
```

can be transported to the actual consumer core in the present two-term
setting, but the operation is **not an ordinary pushout along**
`P -> A_core`.  The class of the sequence lies in `Ext^1(P,K)`, which is
contravariant in `P`.  Transport to an extension of `A_core` by `K` is an
Ext-lifting problem.

For the current isogeny

```text
P       = [ P1 --phi-->  P0 ],
A_core  = [ P1 --3phi--> P0 ],
F1=I,   F0=3I,
```

that lifting problem has an explicit integral solution.  In the canonical
degreewise splitting, write

```text
d_L = [ phi   0 ]
      [  C   R_K].                                  (1)
```

Then retain the same lower coupling and define

```text
d_E = [ 3phi  0 ]
      [   C  R_K].                                  (2)
```

This gives an integral exact sequence

```text
0 -> K -> E -> A_core -> 0                          (3)
```

and an integral morphism of exact sequences, identity on `K`, covering `F`:

```text
F_tilde,1 = diag(I_P1,I_K1),
F_tilde,0 = diag(3I_P0,I_K0).                       (4)
```

Thus the old extension direction is retained: the transported class is in
`Ext^1(A_core,K)`.  It is not a reversal into `Ext^1(K,A_core)`.

## 1. Why this is not a pushout

An ordinary pushout of the short exact sequence is covariant in the kernel:
it accepts a map `K -> K'`.  A map on the quotient `P -> A` does not form the
required span.  There is no canonical map `P -> L` unless the extension has
already been split.

Simply composing `L -> P -> A` also fails.  Even for the split sequence with
`L=P=Z` and `P -> A` multiplication by three, the composite has image `3Z`
and is not an extension surjecting onto `A=Z`.

In derived language, if `alpha in Ext^1(P,K)` is the old class, a compatible
extension exists precisely when

```text
alpha = F^*(beta),  beta in Ext^1(A,K).              (5)
```

This need not hold for a general `F`.  For example, let
`F:P=Z/3 -> A=Z` be the zero map.  Then `Ext^1_Z(A,Z)=0`, while
`Ext^1_Z(P,Z)=Z/3`; hence `F^*` cannot hit a prescribed nonzero class.  The
present construction works for a special, visible reason: `F1=I`, so the representative
`C:P1 -> K0` is also a representative on `A_core,1=P1`.

## 2. Block check and exactness

Direct multiplication gives

```text
d_E F_tilde,1 = F_tilde,0 d_L

 [3phi 0][I 0]   [3I 0][phi 0]
 [  C R ][0 I] = [ 0 I][ C  R].                    (6)
```

Both rows of (3) are degreewise split exact over `Z`, using the same labelled
kernel and quotient bases as the canonical matched-core construction.  Pulling
(3) back along `F` recovers (1) literally: degree one uses `F1=I`, and in
degree zero the fibre condition identifies the `A0` coordinate `3p` with the
old `P0` coordinate `p`.

No divisibility of `C` and no integral nullhomotopy of `C` are required.
Those conditions would arise only if one insisted on a different rational
normalization or tried to split/reverse the extension.

## 3. Evaluation and the `a=3` consumer

The canonical quotient satisfies

```text
epsilon_L = (epsilon_P,0),
```

because `K0=ker(J0)` and `epsilon_L=epsilon_actual J0`.  Put

```text
epsilon_E=(epsilon_actual,0).                        (7)
```

Then

```text
epsilon_E F_tilde,0 = 3 epsilon_L.                  (8)
```

Moreover `epsilon_E d_E` is divisible by three.  Therefore evaluation modulo
three descends to exactly the actual `a=3` consumer, while the retained kernel
block is evaluation-zero.  The coupling `C` lands in `K0` and cannot alter the
consumer's `A0` coordinate.

Equation (8) is the sharp integral statement.  Exact primitive evaluation
preservation over `Q` uses

```text
f0=I, f1=(1/3)I.                                    (9)
```

If the map on `K` remains the identity, the chain equation then forces the
rationally normalized target extension to have

```text
d_E,prim = [ 3phi   0 ]
           [   3C  R_K].                            (10)
```

Indeed `(3C)(1/3)=C`.  This is an integral target complex and still carries
the same `a=3` consumer, but its comparison from `L` is rational with exact
denominator three.  Thus there are two distinct valid normalizations:

| normalization | target coupling | comparison | evaluation |
|---|---:|---|---|
| integral isogeny | `C` | `F1=I,F0=3I` on `P`; identity on `K` | scaled by `3` |
| primitive rational | `3C` | `f1=(1/3)I,f0=I` on `P`; identity on `K` | preserved exactly |

Already for `phi=[1]`, the chain equation `3f1=f0` and primitive condition
`f0=1` force `f1=1/3`.  Hence an integral primitive evaluation-preserving
comparison does not exist.  The alternatives are precisely:

- use the integral model (2)-(4) and accept evaluation scaling by three;
- use the rational model and pay denominator three;
- impose extra divisibility/coboundary data which are absent here.

## 4. Torsion of the transported comparison

The cone of `F_tilde` fits into a degreewise split exact sequence

```text
Cone(id_K) -> Cone(F_tilde) -> Cone(F).              (11)
```

The first cone is integrally contractible.  Consequently

```text
H_i Cone(F_tilde) = H_i Cone(F),
H_i=0 for i>0,
H_0=(Z/3)^m.                                        (12)
```

Here

```text
B: m=4q+8,
R with the natural halo: m=4q+9.                    (13)
```

The exponent is three but the order is `3^m`.  Transporting the extension
therefore preserves the clean controlled-isogeny theorem, but it does not
turn the rank-growing finite group into one cyclic charge.  Any once-paid
claim still needs a consumer quotient and determinant-kernel invisibility.

## 5. Window naturality

The labelled quotient maps, kernel bases, and coupling are defined by the
same local interpolation and target-label formulas as the matched core.  If
the repaired literal transition is written in the canonical `P+K` bases, it
is block diagonal on the quotient/kernel split and commutes with both (1) and
(2).  It also commutes with (4) and preserves (7).

The checker verifies these identities exactly for `q=1 -> 2` on B and R.
For R the one-cell halo is essential: omitting it restores the earlier top-row
naturality failure.  The formulas are all-window local, but the current exact
matrix regression remains `q=1,2`; no unsupported global endpoint or Schanuel
claim is made.

## 6. Exact regression

| face, q | `m` | `rank C` | cone homology |
|---|---:|---:|---|
| B, 1 | 12 | 5 | `H0=(Z/3)^12`, positive zero |
| B, 2 | 16 | 7 | `H0=(Z/3)^16`, positive zero |
| R, 1 | 13 | 8 | `H0=(Z/3)^13`, positive zero |
| R, 2 | 17 | 10 | `H0=(Z/3)^17`, positive zero |

Run

```text
python computations/t4_consumer_extension_ext_lift.py
```

It constructs canonical integral kernel bases, reconstructs (1), builds (2),
checks (3)-(8), verifies the Smith factors and positive-degree acyclicity of
the cone, tests B/R adjacent-window naturality, and checks the variance and
denominator counterexamples.  It emits
`T4_CONSUMER_EXTENSION_EXT_LIFT=PASS`.
