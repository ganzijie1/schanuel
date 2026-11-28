# Schanuel OM-4 degenerating theta-chain audit

Date: 2026-11-26

## 1. Verdict

`OM-4` cannot currently be constructed strictly from the toric one-motive

```text
M_t = [u : Z -> G_m^s],   u(1) = (a_1,...,a_s),   a_i = exp(t_i).
```

There are two separate stopping points.

1. **Strict stopping point.** For `s > 1`, `M_t` is not itself the polarized log 1-motive needed
   for a semi-abelian theta degeneration. If `X = Hom(G_m^s,G_m) = Z^s` and `Y = Z`, a
   polarization would require an injective map `Y -> X` with finite cokernel. This forces
   `rank Y = rank X`, which fails. Even for `s = 1`, an ordinary one-motive over a trivial log
   point does not provide the nontrivial positive boundary pairing: one must add a degeneration
   parameter.
2. **Repaired stopping point.** After adding a rank-`s` lattice, a log parameter `q`, a positive
   definite monodromy form, and theta-model choices, one can construct a polarized degeneration
   whose unit data contain the `a_i`. But its Riemann theta section is not an automorphic theta-lift
   operator. No theorem supplies the dual pairs, Weil representation, injective stage maps,
   seesaw/Rallis return identity, or finite-divisor jet gain required by the multilevel amplifier.

Thus the first literal invalid arrow is

```text
M_t  -/->  pointwise polarizable boundary log 1-motive with a theta line.       (1.1)
```

After the minimal polarization-envelope repair, the first still-invalid arrow is

```text
degenerating Riemann theta section
  -/-> labelled automorphic theta-lift stage L_j satisfying TMA-2--TMA-7.        (1.2)
```

This audit constructs neither arrow by analogy and does not prove Schanuel's conjecture.

## 2. Exact input and required OM-4 output

The exact Schanuel object is the rank-one-lattice toric one-motive `M_t`; replacing it silently by
`[Z^s -> G_m^s]` is forbidden because the period field and motivic dimension comparison must first
be proved. The multilevel amplifier requires much more than a theta function:

```text
OM4-1  a family extending over a semi-abelian/log boundary;
OM4-2  m typed operators L_j between labelled witness spaces;
OM4-3  preservation of the relation prime, endpoint determinant and integral basis;
OM4-4  nonvanishing/injectivity at every stage on the actual relation line;
OM4-5  a strictly positive finite-divisor jet/valuation increment at every stage;
OM4-6  a seesaw/Rallis-type return to the same global determinant;
OM4-7  uniform boundary, denominator and archimedean cost bounds.
```

A semi-abelian limit and a convergent Fourier--Jacobi expansion establish at most part of `OM4-1`.
They do not imply `OM4-2`--`OM4-7`.

## 3. Polarization obstruction for the literal one-motive

For a log 1-motive `M=[Y -> G_log]` with torus `T`, put `X=Hom(T,G_m)`. Its dual has type
`(Y,X)`. In Kajiwara--Kato--Nakayama's definition, a polarization `M -> M*` contains a map

```text
h_{-1} : Y -> X
```

which is injective with finite cokernel. It also satisfies a positive/nontrivial boundary pairing
condition. Consequently `rank Y=rank X`.

For `M_t`,

```text
rank Y = 1,       rank X = s.
```

Hence `M_t` cannot be pointwise polarizable in this sense when `s>1`. This is an algebraic rank
obstruction, not a missing estimate. The log-abelian equivalence applies to **pointwise
polarizable** log 1-motives, so it cannot be invoked on `M_t` before repairing this mismatch.

For `s=1`, rank is no longer the problem, but degeneration is still extra data. The standard
polarized example is `[Z -> G_{m,log}]`, `1 |-> q`, where the image of `q` is boundary-nilpotent.
The fixed unit `a=exp(t)` over a trivial log base has no such monodromy class. A family such as
`1 |-> q a` introduces the missing log parameter; it is not data already contained in `M_t`.

Source: Kajiwara--Kato--Nakayama define log 1-motives and their duals, require
`Y -> X` injective with finite cokernel in a polarization, and identify pointwise polarizable log
1-motives with log abelian varieties with constant degeneration:
<https://www.cambridge.org/core/services/aop-cambridge-core/content/view/CAD4D6F80461589782C345C548CA2695/S002776300000951Xa.pdf/logarithmic-abelian-varieties.pdf>.

## 4. A minimal polarization envelope is constructible

The rank obstruction does not mean that the tuple can never occur in degeneration data. It means
that doing so requires a larger object and extra choices.

Let `K_t=Q(a_1,...,a_s)` and work over the standard log DVR `R=K_t[[q]]`. Set

```text
X = Y = Z^s,          T = Hom(X,G_m) = G_m^s.
```

Choose:

* a positive-definite symmetric integral form `B : X x Y -> Z`;
* a symmetric bicharacter `c : X x Y -> K_t^*` whose first column satisfies
  `c(e_i,e_1)=a_i` (and hence `c(e_1,e_i)=a_i`).

Define the logarithmic pairing by

```text
<x,y> = q^(B(x,y)) c(x,y).                                      (4.1)
```

With `h_{-1}=id : Y -> X`, positivity of `B` supplies the boundary positivity and symmetry of
`B,c` supplies the polarization symmetry. The corresponding map `u_q:Y->T_log` has the original
vector `(a_i)` as the unit part of its first column, after removing the explicit powers of `q`.

This gives a plausible polarized **envelope** `P_{t,q}`. It is not an identification with `M_t`:

* the lattice rank has changed from `1` to `s`;
* `s-1` additional generators and the parameter `q` have been added;
* recovering `M_t` requires selecting the first generator and stripping monodromy factors;
* independence of the final determinant from `B`, `c`, the model, and the selected generator is
  not automatic;
* the period-field and height costs of this enlargement must be compared explicitly.

Therefore the envelope repairs only the existence of polarized degeneration data. It does not
repair `OM4-2`--`OM4-7`, nor may it replace `M_t` in the Schanuel period target without a comparison
theorem.

## 5. Available semi-abelian and theta tools

### 5.1 Log 1-motives and log abelian varieties

Kajiwara--Kato--Nakayama provide:

* the dual log 1-motive and the canonical `X x Y` pairing;
* the precise polarization conditions;
* the equivalence between pointwise polarizable log 1-motives and log abelian varieties with
  constant degeneration;
* positive-definite real forms associated with polarized analytic log tori.

These tools justify the rank obstruction and the geometric envelope. They do not define an
automorphic theta lift or an arithmetic jet amplifier.

### 5.2 Mumford--Faltings--Chai degeneration

For polarized degeneration data, Mumford's construction and the Faltings--Chai framework build
semi-abelian/projective models and algebraic theta data, after the usual base changes and
polyhedral choices. This can turn `P_{t,q}` into a family carrying an ample line bundle and theta
sections. It requires a polarization and admissible degeneration data; it does not accept the
unpolarized literal `M_t` as input.

### 5.3 Stable semiabelic limits

Alexeev--Nakamura prove that a one-parameter family of principally polarized abelian varieties with
theta divisors admits, after finite base change, a canonical compactified limit with an ample line
bundle and a Cartier theta divisor:
<https://arxiv.org/abs/alg-geom/9608014>.

This is a theorem about limits of polarized abelian varieties and theta divisors. It does not state
that an arbitrary toric one-motive is such a family, and it does not produce a tower of theta
correspondences.

### 5.4 Analytic theta asymptotics

Wilms controls degeneration of the norm of the Riemann theta function in a family of principally
polarized abelian varieties over a punctured complex disc using the associated polarized real
torus:
<https://arxiv.org/abs/2101.04024>.

This is useful for the archimedean boundary term in `OM4-7`. It supplies neither finite-divisor
integrality nor stagewise injectivity, and its asymptotic normalization can remove powers of `q`
that would otherwise be mistaken for multiplicity gain.

## 6. Riemann theta is not the RH theta lift

The word `theta` names two different typed constructions here.

| construction | input | output | relevant identity |
|---|---|---|---|
| Riemann/Mumford theta | polarized (semi-)abelian variety and line bundle | section/divisor or Fourier--Jacobi series | transformation law and degeneration expansion |
| automorphic theta lift | reductive dual pair, Weil representation, Schwartz datum and automorphic form | automorphic form on the partner group | seesaw and Rallis inner-product formula |

The first does not canonically determine the second. From a theta section on `P_{t,q}` there is no
specified dual pair `(G_j,G_{j+1})`, Weil representation `omega_j`, Schwartz datum, source/target
automorphic quotient, Petersson pairing, or sharp finite datum. Consequently there is no typed map

```text
L_j : H_{j-1} -> H_j
```

to which the RH injectivity, seesaw, and Rallis interfaces can be applied. Calling multiplication,
differentiation, or Fourier--Jacobi coefficient extraction a "theta lift" would be a change of
type unless separate theorems establish all TMA fields.

This category mismatch is the first un-repaired arrow after the polarization envelope.

## 7. Stagewise OM-4 audit

| stage | status | evidence or missing theorem |
|---|---|---|
| literal `M_t` is pointwise polarizable | **false for `s>1`** | `rank Y=1`, `rank X=s`; polarization requires finite-cokernel injection `Y->X` |
| introduce a log degeneration of literal `M_t` | **extra data** | even in rank one, a boundary parameter `q` is required |
| polarized envelope `P_{t,q}` | **constructible with choices** | formula (4.1), positive `B`, symmetric unit bicharacter `c` |
| log/semi-abelian family | **available conditionally** | log-abelian/Mumford theory after admissibility and model choices |
| theta line and degenerating theta section | **available conditionally** | polarized degeneration and compactification theory |
| recover exact `M_t` endpoint and labels | **open** | requires period-field, determinant, basis and height comparison after stripping `q` |
| one automorphic theta-lift stage | **open; first repaired failure** | no dual pair/Weil representation/Schwartz-to-one-motive bridge |
| `m` compatible labelled stages | **open** | no tower or label-preservation theorem |
| stagewise nonvanishing | **open** | theta sections may vanish on their theta divisor; no Rallis injectivity applies |
| finite-divisor jet gain | **open** | no inert-prime/Hecke derivative theorem over the spread of `K_t` |
| common seesaw/Rallis return | **open** | no common automorphic period or Gram owner |
| positive net gain after boundary loss | **open** | powers of `q`, denominators and model heights are uncontrolled |

Hence no positive chain length `m` satisfying the full OM-4 contract is currently certified.

## 8. First invalid-arrow theorem

The strict obstruction can be packaged as follows.

```text
Proposition (rank obstruction).
Let s>1 and M_t=[Z -> G_m^s]. There is no polarization of M_t as a log
1-motive in the Kajiwara--Kato--Nakayama sense, because its lattice map in
any polarization would be an injection Z -> Z^s with finite cokernel.
```

The proof is immediate: a finite-cokernel injection of finite free abelian groups preserves rank.
This proposition blocks a direct invocation of semi-abelian theta degeneration on `M_t`.

The repaired branch requires a new theorem of a different scale:

```text
PolarizedEnvelopeToAutomorphicThetaChain

For a chosen envelope P_{t,q}, construct dual pairs, Weil data, integral
Schwartz data and labelled spaces H_j so that the resulting theta lifts
preserve the literal M_t determinant, are stagewise injective, gain a
strict finite-divisor jet at each level, and return by a seesaw/Rallis
identity with uniform q-, height- and denominator costs.
```

No audited one-motive, semi-abelian degeneration, or theta-asymptotic theorem proves this statement.

## 9. Falsification tests

A proposed OM-4 construction fails if it does any of the following.

```text
G1  Calls M_t polarized for s>1 without a finite-cokernel map Z -> Z^s.
G2  Replaces M_t by [Z^s -> G_m^s] without comparing period fields,
    motivic dimensions, endpoint determinants and heights.
G3  Introduces q but does not charge q-adic vanishing and denominator losses.
G4  identifies a Riemann theta section with an automorphic theta lift by name.
G5  Counts theta/Fourier-Jacobi coefficients as levels without typed maps L_j.
G6  infers stagewise nonvanishing from existence of a theta divisor/section.
G7  infers finite-divisor jet gain from complex analytic convergence.
G8  invokes seesaw or Rallis without a dual pair, Weil representation,
    automorphic forms and a common nonzero pairing.
G9  strips leading q-powers without proving that the normalized special value
    is the same global determinant consumed by Common--Roy.
```

## 10. Research consequence

The geometric part of OM-4 should be split into two explicit projects.

1. **Envelope comparison:** construct `P_{t,q}` over an arithmetic spread and prove that a normalized
   theta/Fourier--Jacobi coefficient specializes to the literal Common--Roy determinant of `M_t`,
   with period-field, divisor and height comparison.
2. **Automorphic realization:** only after that comparison, attach a genuine reductive-dual-pair
   theta lift and prove TMA-2--TMA-7. The first target is one injective labelled stage with one
   positive finite-divisor increment, not an unverified multilevel tower.

Until both projects are completed, OM-4 remains open. The polarization envelope is a useful new
geometric construction, but it is conditional infrastructure rather than a Schanuel proof.

## 11. Source anchors

* Kajiwara, Kato, Nakayama, *Logarithmic abelian varieties*:
  <https://www.cambridge.org/core/services/aop-cambridge-core/content/view/CAD4D6F80461589782C345C548CA2695/S002776300000951Xa.pdf/logarithmic-abelian-varieties.pdf>.
* Alexeev, Nakamura, *On Mumford's construction of degenerating abelian varieties*:
  <https://arxiv.org/abs/alg-geom/9608014>.
* Faltings, Chai, *Degeneration of Abelian Varieties*:
  <https://link.springer.com/book/10.1007/978-3-662-02632-2>.
* Wilms, *Degeneration of Riemann theta functions and of the Zhang--Kawazumi invariant*:
  <https://arxiv.org/abs/2101.04024>.
* Local contracts audited here:
  `SCHANUEL-ONE-MOTIVE-THETA-BRIDGE-AUDIT.md` and
  `SCHANUEL-MULTILEVEL-THETA-MULTIPLICITY-AMPLIFIER.md`.
