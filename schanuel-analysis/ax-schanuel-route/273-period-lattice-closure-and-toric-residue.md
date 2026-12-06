# Period-lattice closure and the toric residue

## 1. Algebraizing the period translations

Write `tau=2 pi i`.  After adjoining `tau` as an additive coordinate, the
maps

```text
sigma_k:(x_1,...,x_n,tau,y_1,...,y_n)
        |->(x_1+k_1 tau,...,x_n+k_n tau,tau,y_1,...,y_n)   (1.1)
```

are linear algebraic automorphisms defined over `Q`, with degree independent
of `k`.  Moreover

```text
exp(x_i+k_i tau)=exp(x_i),                                 (1.2)
```

so every `sigma_k(p,tau)` remains on the exponential graph.  Unlike the
endomorphisms `[k]` in note 272, period translations have no degree growth.

If `tau` is independent of the original additive coordinates, adjoining it
preserves the Schanuel defect: both the `Q`-linear rank and the transcendence
degree rise by at most one.  If it is dependent, that dependence is a
separate period-relation branch and must be retained explicitly.

## 2. Zariski closure of all period translates

Let `W'` be an algebraic locus containing `(p,tau)`, and let `pr_y(W')` be
its toric projection.  Since the integer grid `tau Z^n` is Zariski dense in
`G_a^n` for `tau!=0`, one always has

```text
closure(union_(k in Z^n) sigma_k(W'))
  =G_a^n + W',                                             (2.1)
```

where the right side denotes saturation by the coordinate additive
subgroup.  In particular its toric projection is still `pr_y(W')`.

For the additive-cylinder normal form of note 246,

```text
W=L_a x Y,
```

equation (2.1) becomes exactly

```text
closure(union_k sigma_k(W))=G_a^n x Y.                    (2.2)
```

Consequently the ideal common to all period translates is

```text
intersection_k I(sigma_k(W))=I(Y)                         (2.3)
```

inside the coordinate ring (with the harmless `tau` coordinate retained).

### Proof of (2.2)--(2.3)

For every fixed point of `L_a x Y`, its `Z^n tau` translates are Zariski
dense in the full additive fibre `G_a^n` and keep the toric coordinate
fixed.  Their union is therefore dense in `G_a^n x Y`.  The reverse
inclusion is immediate because no `sigma_k` changes `y`.  Taking radical
ideals gives (2.3).

## 3. What the multiplicity theorem sees

All period-grid generators lie in the additive subgroup

```text
H=G_a^n x {1}.                                             (3.1)
```

Thus a Philippon multiplicity estimate cannot force a period-grid auxiliary
to vanish outside additive cosets.  Its obstruction subgroup is precisely
`H`; equation (2.2) is the geometric realization of that obstruction.
There is no contradiction, because every equation of `Y` already gives a
nonzero polynomial vanishing on every period translate.

## 4. Consequence

Period translations are useful for removing additive dependence and for
detecting the additive-cylinder branch, but by themselves they supply no
motion in the torus.  After saturation their entire residue is the original
codimension-two toric locus `Y`.  Any successful period-based proof must
therefore be coupled to a second operation that changes the toric
coordinates while retaining controlled degree and height.  Coordinatewise
integer powers do change the torus, but note 272 shows their degree and
critical-exponent costs.  This identifies the exact two-operation problem:

```text
bounded-degree additive period motion
        +
strictly economical multiplicative motion.                (4.1)
```

Neither component alone excludes the remaining cylinder.

