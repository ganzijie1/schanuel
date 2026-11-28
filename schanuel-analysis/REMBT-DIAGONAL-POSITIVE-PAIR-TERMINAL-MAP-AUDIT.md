# REMBT diagonal positive-pair terminal-map audit

## 0. Outcome

Positive terminal residuals at two points on a derivative diagonal do not
imply strict transport between their actual terminal groups.

The first gap-four candidate supplied by the sequential diagonal search is

```text
(q,B,T,p)=(7,9,29,2) to (11,9,33,2),
eta=1 at both ends.                                     (0.1)
```

Both actual Delta-saturated distinguished groups have 2-primary part
`Z/2`.  Nevertheless the induced map

```text
D^4 on Hbar[2-infinity] is zero,
ker(D^4)=Z/2,   coker(D^4)=(Z/2).                     (0.2)
```

The target terminal character pulls back to zero, so there is no unit
multiplier.  Thus this positive pair does not provide `RE-2`.

Separately, a narrow active-balance search finds an adjacent positive pair

```text
ADJACENT_ACTIVE_PAIR: (14,7,46,2) to (15,7,47,2),
eta=1 to eta=2.                                       (0.3)
```

Its actual derivative map is audited below.  Neither discovery changes the
requirement that strictness be checked on actual homology rather than on
residual lengths.

## 1. Exact map construction

For each level form

```text
A=W^-,
Nbar=sum_(j>=0) Delta^j(W^+ + L_T D(P)),
Hbar=(Delta P+Nbar)/Nbar.                             (1.1)
```

Ordinary differentiation gives

```text
D^s:(q+s,T+s)->(q,T).                                 (1.2)
```

It commutes with `Delta`, sends the source `P` lattice into the target `P`
lattice, and sends source `Nbar` into target `Nbar`.  The checker expresses
(1.2) in exact HNF bases of `A`, `Nbar`, and `Delta P+Nbar`; every coordinate
matrix is integral.

If `E_s,E_t` are bases of the distinguished lattices and `R_s,R_t` their
relation matrices, the induced map is the integral matrix `M` defined by

```text
D^s E_s^t=E_t^t M.                                    (1.3)
```

Its cokernel on terminal homology has presentation

```text
[R_t | M].                                             (1.4)
```

This computes the actual map, rather than comparing the two groups only by
their abstract Smith forms.

## 2. Gap-four candidate

For (0.1), exact data are

```text
Smith_2(Hbar_target)=(1),
Smith_2(Hbar_source)=(1),
Smith_2(coker D^4)=(1),
2-length(kernel D^4)=1.                               (2.1)
```

Therefore the map between the two order-two groups is zero.  Both raw
relation lattices are already Delta-stable, so this is not caused by the
closure repair.

The terminal characters `chi_t,chi_s` are constructed from the leading
coefficient congruences.  Exact pullback gives

```text
chi_t M=0 mod 2,       chi_s !=0 mod 2.               (2.2)
```

There is no `u in F_2^x` with `chi_t M=u chi_s`.

The ordinary top-degree multiplier is

```text
(33)_4=33*32*31*30=982080,   v_2((33)_4)=6.           (2.3)
```

Divided-power differentiation has formal multiplier one, but conversion to
the actual integral terminal lattices absorbs a nonunit normalization.  The
actual computation (2.1)-(2.2), not the free divided-power model, decides
strictness.

## 3. Tor and Fitting ledger

At both endpoints of (0.1), `Hbar[2-infinity]=Z/2` and the marked generator
satisfies

```text
Ann(e)=(2)=Fitt_0(Hbar):Fitt_1(Hbar).                 (3.1)
```

Thus the individual marked higher-Fitting criterion holds at each endpoint.
It does not make the derivative map strict.

Since the induced homomorphism `Z/2->Z/2` is zero, reduction modulo two gives

```text
Tor_1(Hbar_source,F_2) -> Tor_1(Hbar_target,F_2)
is the zero map.                                      (3.2)
```

Both its kernel and cokernel have dimension one.  Hence derived
specialization contains a nonzero marked Tor-control defect.  This is the
precise failure of transporting (3.1) along `D^4`.

```text
TOR1_MARKED_MAP_MOD_2: ZERO
INDIVIDUAL_MARKED_FITTING_CRITERIA: TRUE              (3.3)
```

Positive residuals record existence of two separate characters; they carry
no assertion about the map between their marked generators.

## 4. Adjacent active-balance search

The sequential scanner uses

```text
B near q^(4/5),
T=floor(qB/2)-delta, 0<=delta<16,                    (4.1)
```

matching `beta/alpha=(3/5)/(3/4)=4/5`.  It stores only four DVR saturation
profiles for the current `(q,B,p)` and discards them before advancing.

In the declared path

```text
11<=q<=14,
round(q^(4/5))-2<=B<=round(q^(4/5))+2,
p<=B,                                                (4.2)
```

the first adjacent double-positive record is (0.3), three degrees below the
target half-rank boundary `floor(14*7/2)=49`.  This is first-in-declared-scan
minimality, not global minimality over all `B`.

For this pair the exact actual data are positive:

```text
Smith_2(Hbar_target)=Smith_2(Hbar_source)=(4),
ker(D)=0,       coker(D)=0.                           (4.3)
```

Thus `D` is an isomorphism between two copies of `Z/16`.  On the common
terminal target `Z/2`, exact character pullback gives

```text
chi_target D = chi_source mod 2,                      (4.4)
```

so the terminal unit multiplier is `1`.  The ordinary top multiplier is
`47`, also a 2-adic unit.  Since the group map is an isomorphism, its induced
map on `Tor_1(-,F_2)` is an isomorphism, and the cyclic marked Fitting
staircase is transported exactly.

The source residual has length two while the target residual has length one.
Equation (4.4) therefore compares the common mod-two marked layer; it does
not identify the source's additional mod-four terminal precision with a
target of the same size.

This is a genuine finite `RE-2--RE-4` success, not yet a uniform diagonal
tower.  It also shows why the failed gap-four candidate cannot justify a
categorical no-go for differentiation.

## 5. Consequence for REMBT

The diagonal derivative remains a valid raw chain map and is compatible with
Delta saturation.  What fails in the gap-four example is exactly the extra
REMBT assertion

```text
D^s e_source = unit * e_target.                       (5.1)
```

Accordingly, a useful search must filter candidates in this order:

```text
eta_source,eta_target>0;
actual Hbar primary groups nonzero;
induced Hbar map nonzero/surjective;
terminal-character pullback differs by a unit;
Tor map and complete Fitting shift are controlled.    (5.2)
```

Stopping after the first line produces false positives such as (0.1).

## 6. Status

```text
GAP_FOUR_POSITIVE_RESIDUALS_IMPLY_STRICT_TRANSPORT: FALSE
GAP_FOUR_ACTUAL_H_GROUPS: BOTH_Z_OVER_2
GAP_FOUR_DERIVATIVE_MAP: ZERO
GAP_FOUR_UNIT_TERMINAL_MULTIPLIER: NONE
GAP_FOUR_TOR_CONTROL: FALSE
ADJACENT_ACTIVE_PAIR: (14,7,46,2) to (15,7,47,2)
ADJACENT_ACTUAL_H_GROUPS: BOTH_Z_OVER_16
ADJACENT_DERIVATIVE_MAP: ISOMORPHISM
ADJACENT_TERMINAL_UNIT_MULTIPLIER_MOD_2: 1
ADJACENT_TOR_AND_CYCLIC_FITTING_TRANSPORT: TRUE
DERIVATIVE_DELTA_SATURATION_COMPATIBILITY: TRUE
REMBT_RE2_UNIFORM_STRICT_MARK: OPEN
SCHANUEL_PROVED: FALSE
```

## 7. Reproduction

Default low-memory exact map checks:

```powershell
python computations/check_rembt_diagonal_positive_pair_terminal_map.py
```

Re-run the active-balance DVR scan as well:

```powershell
python computations/check_rembt_diagonal_positive_pair_terminal_map.py --scan
```
