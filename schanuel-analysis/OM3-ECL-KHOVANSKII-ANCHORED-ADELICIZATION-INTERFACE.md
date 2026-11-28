# OM-3 interface on the exponential-algebraic core

Date: 2026-11-26

## 0. Status and scope

This note joins two already established audits:

- `EXPONENTIAL-ALGEBRAIC-REDUCTION.md` reduces a hypothetical Schanuel
  counterexample to an essential counterexample in `ecl(emptyset)` and then
  gives that tuple a finite nonsingular Khovanskii certificate;
- `POINT-TO-MODEL-ARITHMETIC-HEIGHT-AUDIT.md` disproves an unrestricted
  point-to-model theorem, while isolating
  `AnchoredFiniteSpaceAdelicization` as the missing restricted bridge.

The result below is an interface specification, not a construction of that
bridge.  Schanuel's conjecture is not proved, and `OM-3` remains open.

## 1. The exact reduction prefix

For a finite tuple `a`, write

```text
delta(a) = trdeg_Q Q(a,exp(a)) - ldim_Q(a).
```

If Schanuel fails, the essential-counterexample reduction has the following
logical form:

```text
exists a [delta(a)<0]
  => exists ell>=1 and exists y=(y_1,...,y_ell) such that
       (i)  y is Q-linearly independent,
       (ii) delta(y)<0 and y is essential,
       (iii) y belongs to ecl(emptyset)^ell,
       (iv) exists a finite nonsingular Khovanskii certificate K with
            Cert(K,y).
```

Finite character permits one certificate to cover all coordinates of this
particular `y`, possibly after adjoining auxiliary variables and flattening
nested exponential terms.  It does not produce one certificate common to all
essential counterexamples.

Consequently, the weakest sufficient quantifier pattern for a restricted
bridge is

```text
forall essential y in ecl(emptyset)^ell,
  exists K [Cert(K,y) and RestrictedBridge(y,K)].          (1.1)
```

A cleaner and stronger theorem may instead prove

```text
forall (y,K), Cert(K,y) => RestrictedBridge(y,K).          (1.2)
```

The distinction matters.  Certificate-dependent constants are allowed;
constants depending on a growing scale `N`, on the eventual endpoint, or on
its unknown complex value are not thereby allowed.

## 2. The `Q(T)` obstruction lies outside the restricted domain

The Baire construction in the point-to-model audit is stronger than merely
producing a transcendental specialization.  For each `N`, its set `U_N` is
open and dense in `(0,1)`, so

```text
G = intersection over N of U_N
```

is a dense `G_delta`.  A dense `G_delta` in a nonempty real interval is
comeagre and uncountable.  On `(0,1)`, the map

```text
x |-> exp(2*pi*i*x)
```

is injective.  Since `ecl(emptyset)` is countable, its preimage

```text
E = {x in (0,1) : exp(2*pi*i*x) belongs to ecl(emptyset)}
```

is countable.  Therefore `G \ E` is nonempty.  Choosing `alpha` there and
putting `tau=exp(2*pi*i*alpha)` gives

```text
tau notin ecl(emptyset)
```

while retaining infinitely many approximations that make
`P_q(tau)=tau^q-1` smaller than `exp(-q^q)/2` with zero logarithmic Mahler
measure.

Thus the existing `Q(T)` example refutes an adelicization theorem quantified
over every transcendental complex specialization.  It does not refute (1.1)
or (1.2).  This is only a domain separation: it is no evidence that the
restricted bridge is true.

## 3. Certified endpoint data

Fix one certified pair `(y,K)` supplied by Section 1.  Under the contradiction
hypothesis `delta(y)<0`, a corrected Common--Roy argument must first construct
a new nonzero endpoint, rather than lower-bound every Roy-small jet.  For each
scale `N`, let the independently specified data be

```text
D_N(y,K) = (B_K, sigma_y, V_N, Lambda_N, H_N, Delta_N),
```

where:

- `B_K` is an arithmetic model of a finitely generated field containing the
  algebraic data used by the construction;
- `sigma_y` is the prescribed complex evaluation determined by `y`;
- `V_N` is the predetermined finite-dimensional construction space;
- `Lambda_N` is its integral lattice and `H_N` its model/lattice complexity;
- `Delta_N in V_N` is the actual endpoint, proved nonzero by a separate
  multiplicity or intersection argument.

The formation of `B_K`, `V_N`, `Lambda_N`, and `H_N` may use the fixed
certificate, its coefficients, its depth, and its inverse-Jacobian data.  The
height `H_N(f)` may not contain `-log|sigma_y(f)|`, a Green potential singular
at `sigma_y`, or weights recovered by querying those values.

## 4. Certificate-dependent `AnchoredFiniteSpaceAdelicization`

For each fixed certified pair `(y,K)`, and for every sufficiently large `N`,
construct from

```text
(K, B_K, sigma_y, V_N, Lambda_N, H_N)
```

before selecting or evaluating `Delta_N`, a proper adelic curve `S_{K,N}` on
the relevant field and numbers `w_{K,N}>0`, `A_{K,N}>=0`, and `L_{K,N}>=0`
such that:

```text
A1  sigma_y occurs in S_{K,N} as an atom of mass w_{K,N}>0.

A2  for every nonzero f in V_N,
      h_{S_{K,N}}(1:f) <= A_{K,N} H_N(f) + L_{K,N}.

A3  S_{K,N}, w_{K,N}, A_{K,N}, and L_{K,N} are uniform over V_N,
    are fixed before Delta_N is selected, and are not constructed by
    querying |sigma_y(f)| for f in V_N.

A4  for the separately proved nonzero endpoint Delta_N,
      (A_{K,N} H_N(Delta_N)+L_{K,N})/w_{K,N}
        <= C_K N^(u-epsilon_K),
    where epsilon_K>0 and the power saving is sufficient for the fixed
    Common--Roy upper-bound exponent u.
```

The exact functions in A4 may be replaced by the actual Common--Roy scale,
but the strict asymptotic margin must survive.  Dependence of `C_K`, the
starting scale, and lower-order losses on the fixed certificate is permitted.
The construction must still be uniform in `N` at the level of the required
power saving; writing an arbitrary `C_{K,N}` would make A4 empty.

This is a finite-space theorem: it need not compare heights on all elements
of the field.  It must, however, cover every element of the predetermined
`V_N` before the endpoint is chosen.  A theorem made only for the already
known `Delta_N` can encode `|sigma_y(Delta_N)|` into compensating place
weights and is circular.

## 5. Sufficiency calculation and remaining obligations

Properness and A1 give, for nonzero `Delta_N` with designated value below
one,

```text
w_{K,N}(-log|sigma_y(Delta_N)|)
  <= h_{S_{K,N}}(1:Delta_N).
```

A2 and A4 then imply

```text
-log|sigma_y(Delta_N)| <= C_K N^(u-epsilon_K),
```

which contradicts a strictly stronger Common--Roy analytic upper bound.
This implication is formal once A1--A4 and nonvanishing are proved; none of
those inputs is proved by this interface.

The restricted target therefore still has four independent obligations:

1. construct `Delta_N` from the Roy-small family and `K`;
2. prove `Delta_N != 0` by multiplicity/intersection, without the rejected
   universal jet lower bound;
3. construct `S_{K,N}` non-circularly and prove A1--A3;
4. prove the quantitative, certificate-uniform-in-scale margin A4.

The Khovanskii certificate supplies finite equations, local isolation, and a
nonzero Jacobian.  It does not by itself supply any of obligations 1--4.

## 6. Quantifier audit

The complete minimal research target can be displayed as

```text
forall ell>=1,
forall essential Q-linearly independent y in ecl(emptyset)^ell,
exists a finite K with Cert(K,y),
forall sufficiently large N,
exists S_{K,N},w_{K,N},A_{K,N},L_{K,N},
such that A1--A4 hold for every f in the predeclared V_N,
with S_{K,N} constructed before Delta_N is selected.
```

To derive Schanuel, this bridge must be combined with the still-missing
nonzero Common--Roy endpoint construction and its analytic upper bound.  The
present report proves neither that combined theorem nor Schanuel's
conjecture.  Current status: the unrestricted OM-3 target is false, while the
certificate-dependent restricted OM-3 target remains open.

## 7. Source documents

- `EXPONENTIAL-ALGEBRAIC-REDUCTION.md`, Sections 1--2.
- `EAJLB-INVALIDATION-AND-CORRECTED-TARGET.md`, Sections 3--4.
- `POINT-TO-MODEL-ARITHMETIC-HEIGHT-AUDIT.md`, Sections 4 and 7--8.
