# Note 2070. Two monodromy lifts with the same normal residue force arity descent

## 1. A weaker target than MNRV

Note 2069 writes the invariant-divisor equation as

\[
 \kappa_H+\tau[D_kF]+\rho_H=0                       \tag{1.1}
\]

in the normal line of the selected hypersurface.  MNRV kills `kappa_H` and
`rho_H` separately.  This is sufficient but stronger than necessary.

Suppose the same order-one marked divisor admits two monodromy lifts

\[
 \mathcal N_i=\partial_T+\tau D_{k_i}+R_i,qquad i=1,2, \tag{1.2}
\]

with

\[
 \mathcal N_i(H)\in(H),qquad H_0=UF,quad U(a)\ne0. \tag{1.3}
\]

If their auxiliary normal residues agree at the marked point,

\[
 [U^{-1}R_1(H_0)](a)=[U^{-1}R_2(H_0)](a),           \tag{1.4}
\]

then subtracting their two normal identities cancels the unknown
Kodaira--Spencer class automatically and gives

\[
 \boxed{\tau D_{k_1-k_2}F(a)=0.}                    \tag{1.5}
\]

For distinct rational directions `k_1 != k_2`, this contradicts least
arity.  Call (1.2)--(1.4) a **paired normal-residue collision (PNRC)**.

PNRC is strictly weaker than asking either lift to satisfy MNRV: the common
normal deformation may be arbitrary and nonzero.

## 2. Proof

Applying Note 2069 to each lift gives

\[
 \kappa_H+\tau[D_{k_i}F]+\rho_i=0,qquad i=1,2.      \tag{2.1}
\]

The divisor family and base tangent are the same, so the first summand is
the same.  Subtraction yields

\[
 \tau[D_{k_1-k_2}F]+(\rho_1-\rho_2)=0.              \tag{2.2}
\]

Evaluate at `a` and use (1.4).  Since `tau != 0`, (1.5) follows.  A
rational coordinate change puts `k_1-k_2` on one coordinate axis; degree
drop then makes `F` independent of that coordinate, giving a relation in
arity `n-1`.  This contradicts the minimality assumption.

The same proof works if the two families are not literally identical but
their special fibres are identified with `UF` and their normalized normal
Kodaira--Spencer classes agree.  Thus the invariant formulation is

\[
 \kappa_{H_1}(a)+\rho_1(a)
 =\kappa_{H_2}(a)+\rho_2(a),                          \tag{2.3}
\]

with distinct horizontal directions.

## 3. Why ordinary split suspensions do not satisfy PNRC

For

\[
 H_i(X,T)=F(X-Tk_i),                                  \tag{3.1}
\]

Note 2069 gives

\[
 \kappa_{H_i}=-[D_{k_i}F].                           \tag{3.2}
\]

Hence equality of the two normal classes is already

\[
 [D_{k_1-k_2}F]=0.                                   \tag{3.3}
\]

The split construction does not manufacture PNRC; it satisfies it only
after the desired rational invariance is already present.  This prevents
the new criterion from being a disguised reuse of Note 2067.

## 4. Geometric sources worth testing

PNRC changes the search problem.  One no longer has to algebraize a single
periodization with zero deformation.  It is enough to find two algebraic
realizations of the selected order-one factor whose normal deformation is
identified by geometry but whose deck directions differ.

Three possible sources have the correct formal shape:

1. two boundary components of one semistable compactification identified
   by a correspondence;
2. two Kummer/Hecke levels whose Cartier normal lines are identified before
   their monodromy logarithms are compared;
3. two theta degenerations with a common descended divisor class and
   distinct horizontal branch labels.

Each candidate must pass two audits:

- the identification must preserve the **marked order-one factor** `F`,
  not merely its support or a norm containing `F^m`;
- equality of normal residues must be proved before using the distinct
  monodromy labels.  Theta multiplication or a finite norm alone generally
  changes multiplicities and does not provide (2.3).

## 5. Revised shortest conditional chain

The geometric route now has two parallel sufficient interfaces:

\[
 \begin{array}{rcl}
 \mathrm{MNRV}&\Longrightarrow&D_kF(a)=0,\\
 \mathrm{PNRC}&\Longrightarrow&D_{k_1-k_2}F(a)=0.
 \end{array}                                          \tag{5.1}
\]

Both finish the least-counterexample argument.  PNRC is the weaker target
because it permits a nonzero common deformation class.  The remaining
research question is whether exceptional-intersection geometry, a
semistable boundary correspondence, or a multi-level theta construction
can identify the two marked normal lines without already assuming branch
propagation.

