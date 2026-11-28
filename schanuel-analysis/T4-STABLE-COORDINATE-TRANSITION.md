# Stable all-window coordinate transitions

## Verdict

The zero transition found for literal adjacent inclusions is real, but it is
not an absolute no-go for stable coordinates. Two primitive all-window
systems exist:

1. on the actual production labels, use the diagonal translation
   \((s,t)\mapsto(s+1,t+1)\) rather than the literal lower-left inclusion;
2. on the monic relation-prime subclass, use the standard inclusion of
   normal-form monomials.

The first gives \(J_q=I_2\) on the moving top free cokernel and is checked on
the actual conormal matrices for \(q=0,1,2\). The second gives primitive
inclusions \(L_T\hookrightarrow L_{T+1}\) for all weighted cutoffs.

By contrast, a fixed forward halo with literal inclusions, naive reverse
deletion, and a telescope formed from the zero quotient maps do not recover
a nonzero stable coordinate lattice.

## 1. Why a fixed forward halo does not suffice

Suppose the window at cutoff \(q\) retains a fixed halo of width \(H\), and
one tries to preserve a jet-zero coordinate at \(t=q+H\) under literal
inclusions. After \(H\) production enlargements, the source label
\(s=q+H\) is present. The actual coefficient formula gives

\[
 \Phi\bigl((t,c,0),(s,0,0)\bigr)=1
 \quad\text{when }t=s=q+H.
\]

Thus the old halo coordinate enters the production image after finitely many
steps. This holds for every fixed \(H\) and both colours. Increasing the
finite collar only postpones the failure; it does not produce an all-window
primitive transition.

An infinite forward tail would avoid being overtaken, but it is no longer a
finite-rank endpoint lattice and does not satisfy the required finite-window
height interface.

## 2. Positive construction: recentered forward transition

The existing ordinary-order-one target already contains one forward collar:

\[
 0\le s\le q,
 \qquad 0\le t\le q+1.
\]

Define injective coordinate maps

\[
 \tau^1_q:(s,m,k,r)\longmapsto(s+1,m,k,r),
 \qquad
 \tau^0_q:(t,c,j)\longmapsto(t+1,c,j),
\]

where the role coordinate \(r\) is unchanged. Since every production entry
depends on \(t-s\), simultaneous translation gives, for every \(q\),

\[
 \tau^0_q a_{1,q}=a_{1,q+1}\tau^1_q,
 \qquad
 \tau^0_q P_q=P_{q+1}\tau^1_q.
\]

The conormal six-role coefficient block is independent of \(s\), so the
controlled actual-to-raw maps also commute:

\[
 \tau^1_qS_q=S_{q+1}\tau^1_q.
\]

Let \(\rho_q\) project to the two top jet-zero rows
\((q+1,0,0),(q+1,1,0)\). Translation carries these rows to the next top
rows, hence

\[
 \rho_{q+1}\tau^0_q=\rho_q.
\]

Therefore the coordinate transition is

\[
 J_q=I_2,
\]

which is injective, primitive, and index one for every \(q\).

This construction also preserves the other typed fields. At the node
\(u_0=3\), translation raises the evaluation weight by one:

\[
 \lambda_{q+1}\tau^0_q=3\lambda_q,
\]

and in degree one

\[
 \eta^{\rm act}_{q+1}\tau^1_q=3\eta^{\rm act}_q,
 \qquad
 \eta^{\rm raw}_{q+1}\tau^1_q=3\eta^{\rm raw}_q.
\]

Thus evaluation is natural through multiplication by 3 in both degrees of
`Cone(3)` and `Cone(1)`. This commutes with the already required target map
`Cone(3)->Cone(1)` having degree maps `(3,1)`; it does not identify either
cone with the torsion-free coordinate quotient.

Finally, because \(S_q\) is a repeated fixed block,

\[
 (\tau^1_q)^T G^{\rm act}_{q+1}\tau^1_q=G^{\rm act}_q.
\]

The checker verifies all these identities for the adjacent pairs
\(0\to1\) and \(1\to2\). Their all-\(q\) proof is the displayed
\(t-s\) invariance.

### Scope of the construction

This is a recentered direct system. It does not preserve the literal
low-degree labels: every transition discards the new left boundary and moves
the retained packet one step to the right. It is therefore suitable only if
the CommonRoy assembly is translation-covariant or if the lost left boundary
is supplied as a separately controlled collar. It repairs coordinate
persistence, but does not by itself prove that the asymptotic Roy columns or
their smallness estimates tolerate this recentering.

## 3. Reverse/restriction inverse system

The naive reverse map deletes the new target rows and the new source labels.
It is not a chain map:

\[
 r^0_qa_{1,q+1}\ne a_{1,q}r^1_q.
\]

The first defect is forced by the new source \(s=q+1\), which maps to the old
top target row \(t=q+1\). Deleting that source while retaining the target row
cannot commute with the endpoint.

Likewise, the left inverse of diagonal translation kills the \(s=0\) source
but sends its \(t=1\) output back to \(t=0\), so it also needs a boundary
correction. A reverse system may still be built from a mapping cone carrying
this left collar, but plain coordinate restriction is ruled out by the
literal matrix defect.

## 4. Mapping telescope and derived colimit

For literal inclusions the induced maps on the saturated free quotients are

\[
 \mathbb Z^2\xrightarrow{0}\mathbb Z^2
 \xrightarrow{0}\mathbb Z^2\xrightarrow{0}\cdots.
\]

Its direct limit is zero: every class becomes zero at the next stage. In the
sequential telescope presentation, `1-shift` on the direct sum is the
identity, so both its kernel and cokernel vanish on this quotient system.

Filtered colimits of abelian groups are exact. Consequently no higher
derived-colimit class restores the missing free coordinates. A telescope can
only help after changing the transition maps or enlarging the complexes with
new boundary data.

For the translated system the quotient maps are identities, and its direct
limit is the desired \(\mathbb Z^2\). The telescope records the positive
construction but does not add further arithmetic content.

## 5. Relation-prime stable normal forms

For the monic prime

\[
 P=(Y-X^2),\qquad \operatorname{wt}(X,Y)=(1,2),
\]

the cutoff-\(T\) normal-form lattice is

\[
 L_T=\langle1,X,\ldots,X^T\rangle_{\mathbb Z}.
\]

Ambient monomial inclusion and standard-monomial inclusion satisfy

\[
 \rho_{T+1}I^{\rm amb}_T=I^L_T\rho_T,
\]

and the relation boundary squares commute. The map
\(I^L_T:L_T\hookrightarrow L_{T+1}\) is a primitive direct-summand
inclusion. This is valid for every \(T\), and the checker verifies cutoffs
\(0\) through 4.

More generally, the same argument applies to the integral monic
Groebner--Schreyer subclass whenever standard monomial windows are nested and
normal forms are filtration-strict. Unlike the moving top-row quotient, this
construction preserves fixed low-degree coordinate meanings.

It remains a separate provider: a based map from the actual conormal
production endpoint to this relation-prime normal-form system has not been
emitted for arbitrary primes.

## 6. Decision table

| Scheme | Coordinate transition | Verdict |
|---|---:|---|
| Literal inclusion, fixed halo | eventually zero | no-go for every fixed halo |
| Diagonal translated collar | \(I_2\) | primitive all-\(q\) construction |
| Naive reverse deletion | not a chain map | needs a boundary cone correction |
| Telescope of literal quotient maps | colimit zero | no derived rescue |
| Telescope of translated maps | identity system | stable \(\mathbb Z^2\) |
| Monic normal-form windows | primitive inclusion | stable all-cutoff construction |

## Reproducible audit

Run:

```text
python computations/t4_stable_coordinate_transition.py
```

Expected marker:

```text
T4_STABLE_COORDINATE_TRANSITION=PASS
```

