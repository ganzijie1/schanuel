# At a generic point one pure deck tangent is also enough

Keep the notation of Note 2286 and define the locally nilpotent derivation
\[
 \delta_v=Z\sum_{i=1}^r v_i\frac{\partial}{\partial X_i}
\]
on
`S=Qbar[Z,X_1,...,X_r,Y_1^{+-1},...,Y_r^{+-1}]`.  Its exponential is the
algebraic action `tau_s^*=exp(s delta_v)`.

## Generic tangent lemma

**Lemma.** Let `p` be the `Qbar`-generic point of the irreducible variety
`W`.  For a nonzero `v in Z^r`, the following are equivalent:

1. the pure deck vector `(0,Zv,0)` belongs to `T_p W`;
2. `delta_v I(W) subset I(W)`;
3. `tau_s(W)=W` for all `s in G_a`;
4. `tau_1(p) in W`.

**Proof.** Condition (1) says `(delta_v f)(p)=0` for every `f in I(W)`.
Since `delta_v f` is again a `Qbar`-polynomial and `p` is generic, it
belongs to `I(W)`, proving (2).  It is enough to check this on a finite set
of ideal generators, because the Leibniz rule then gives it for the whole
ideal.

Since `delta_v` is locally nilpotent, (2) implies
\[
 \exp(s\delta_v)I(W)\subseteq I(W)
\]
for every `s`; applying `-s` gives equality, hence (3).  Clearly (3)
implies (4).  Finally (4) implies (3) by the generic one-return lemma of
Note 2286, and (3) implies (1) by differentiating at `s=0`.  `square`

Thus the global arithmetic transport target has an equivalent first-order
form.  If `f_1,...,f_q` generate `I(W)`, it is enough to find a primitive
integer vector `v` satisfying the finite homogeneous system
\[
 \sum_i v_i\,\frac{\partial f_j}{\partial X_i}(p)=0,
 \qquad j=1,\ldots,q.                                      \tag{1}
\]
The nonzero factor `Z(p)=2 pi i` has been cancelled.

## Exact rank formulation

Let
\[
 J_X(p)=\left(\frac{\partial f_j}{\partial X_i}(p)\right)_{j,i}
\]
be the additive Jacobian block.  The remaining theorem may be stated as:

> For the generic point of every kernel-anchored minimal defect-one
> counterexample, `ker J_X(p)` contains a nonzero rational vector.

Clearing denominators makes that vector primitive integral.  This is
strictly sharper than proving merely that `J_X(p)` has a complex kernel:
the latter need not contain any rational direction.  It also explains the
role a Ferrers/Hermite determinant would have to play: force a rational
rank defect in the additive Jacobian block, not merely a high-multiplicity
zero of an auxiliary analytic function.

## Relation to the isolated local algebra

The Artinian algebra of Note 2283 records the transversality failure of
`W` and the exponential graph.  A vector in (1) is a tangent direction of
`W` with zero `Y` component; it is not automatically a tangent direction
of the exponential graph, whose corresponding `Y` component is
`diag(e^b)v`.  Therefore local intersection multiplicity alone does not
force (1).  A valid determinant argument must use the kernel period `Z=T`
and the arithmetic/rational structure to select `v in Q^r`.

This removes all artificial higher-order closure requirements.  It does
not yet prove the rational-kernel assertion.
