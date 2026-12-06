# The middle exterior permutation packet spans the whole Plücker space

Status: THEOREM for the finite high-tail hits, complex Schubert
nonvanishing, packet height, and spanning conclusion; STRUCTURAL INPUT for
a flag-variety exceptional-intersection theorem. Note 980 corrects the
fixed-form quantifier in the first subspace-theorem formulation.

Let `V` have rank `r`, put `k=floor(r/2)`, and let

    H=span(e_(r-k+1),...,e_r)                            (1.1)

be the top Newton-slope tail. Its normalized finite degree is the middle
surplus `S_(r,k)=(7/48)r^2+O(r log r)` of Note 976.

## 1. Unit hits for every coordinate k-plane

For every `k`-subset `J` of `{1,...,r}`, let `E_J` be its coordinate
`k`-plane and choose a permutation matrix `Pi_J` satisfying

    Pi_J(E_J)=H.                                         (1.2)

The high-tail block

    H <-Pi_J- E_J                                        (1.3)

has determinant `+-1`. Thus its reduction at `7` is invertible and the
corresponding exterior cross-class retains the entire top-`k` Newton tail,
not merely one highest invariant factor.

Every `Pi_J` is integral, has determinant `+-1`, and has operator norm one
at every archimedean place. Hence the packet introduces no matrix-height
loss. Its cardinality is

    binom(r,k),       log binom(r,k)=O(r)=o(r^2).         (1.4)

## 2. Complex Schubert coordinates

On the quotient Padé side, Note 975 identifies the evaluation map with
`P_r`. The channel (1.2) reads the `J`-th exterior coordinate through a
`k` by `k` minor of `P_r`. Note 978 proves that every such minor is nonzero
at the common rational chamber point

    x_r=1/(4096r^14),                                    (2.1)

with its prescribed ordered sign. Therefore none of the exterior packet
members is killed by the complex comparison.

## 3. Escape from one exceptional subspace

The vectors

    e_J=e_(j_1) wedge ... wedge e_(j_k),
    |J|=k,                                               (3.1)

are the standard basis of `wedge^k V`. The permutation packet contains one
unit high-tail realization of every vector (3.1). Consequently its values
span the entire space

    dim wedge^k V=binom(r,k).                             (3.2)

If these channels could be realized by one fixed system of local linear
forms and every packet member satisfied one common smallness inequality,
the Absolute Parametric Subspace Theorem would place the whole small set in
one proper linear subspace, contradicting (3.2).

The hypothesis in the preceding sentence is not automatic: the maps
`Pi_J` vary with `J`.  They cannot be treated as one fixed form system
merely because their heights are bounded. Note 980 proves the corresponding
fixed-form determinant no-go and replaces this direct application by a
flag-variety target.

Thus the earlier difficulty that a single high-slope point could hide in
an unknown exceptional subspace is removed. No pigeonhole stabilization
in `r` is needed.

## 4. Exact remaining inequality

It remains to construct the normalized local forms on `wedge^k V` and
prove, uniformly in `J`,

    H_(L,c,Q_r)(e_J)
       <=Delta_L^(1/N) Q_r^(-delta),
    N=binom(r,k),                                        (4.1)

for one fixed `delta>0`. The rational powers of `x_r`, factorial lattice
factors, and their finite denominators must first be cancelled exactly by
the product formula. The only intended positive remainder is the middle
Katz surplus `S_(r,k)log 7`, minus `O(r log r)` transition terms.

In addition to (4.1), the varying permutations must be assembled into one
algebraic family on the flag/Grassmann incidence variety, so that a
moving-target or projective-variety subspace theorem supplies one uniform
exceptional subvariety. The spanning, nonvanishing, and sign parts are
proved in every rank.

The checker `tools/check_middle_exterior_permutation_packet.py` verifies
the unit high-tail blocks and full exterior spanning in exact finite models.
