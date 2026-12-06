# Pure Kummer and double-logarithm connections cannot supply AJR

## 1. Matched-cylinder residual

On the cofactor curve write the primitive residual in a local frame as

`R_ij = V_i(ell_j-A_j) - V_j(ell_i-A_i)`.

The branch monodromy is `ell -> ell + 2 pi i m`, so

`Delta_m R_ij = 2 pi i (V_i m_j - V_j m_i)`.

For full projected Kummer monodromy this is a genuinely moving affine
function of the branch.  Any AJR construction must retain this residual,
not merely a branch-invariant power or norm of it.

## 2. Pure Kummer line-quotient no-go

Put `h_k=ell_k-A_k` and consider the shifted Kummer system

`dH = beta H`,  `H=(1,h_1,...,h_r)^T`.

An algebraic contraction to a line has the form

`y=q_0+q dot h`,

and horizontality for a line connection `dy=omega y` is equivalent to

`dq=omega q`,  `dq_0+q dot beta=omega q_0`.

Whenever `q` is nonzero, the first equation forces
`q=f c` with a fixed projective vector `c in Qbar^r`.  Thus a horizontal
line can see only a fixed logarithmic direction.  The matched residual uses
the moving row

`w=V_i e_j^*-V_j e_i^*`.

It can occur only if `[V_i:-V_j]` is constant.  Even in that degenerate case,
the horizontal line equation is homogeneous, so a nonzero horizontal
solution cannot have the isolated simple zero of `R_ij`.

There is a second, branch-theoretic obstruction.  If a coherent line section
were `q=u R_ij` with `u` generically nonzero, then single-valuedness on a
Kummer overlap would require

`u Delta_m R_ij=0` for every monodromy vector `m`.

Full Kummer rank then forces `w=0`, killing the residual itself.  A
multiplicative change of line frame cannot absorb an additive translation:
the required factor has a logarithmic pole at `R=0` and is not algebraic.

## 3. Double-logarithm gives the symbol but not the quotient

The ordered length-two connection has a period coordinate `K_ij` satisfying

`dK_ij + C_ij = -R_ij nu`,

where `C_ij` is the algebraic correction and `nu` is the cofactor one-form.
This is the exact desired coefficient at the level of a derivative.

However, `K_ij` is a depth-two period coordinate.  In the filtered
connection its derivative is obtained only after solving the first Kummer
equation and inserting the multivalued logarithm into the second one.  It is
not a component of the outer infinitesimal invariant.  The bottom Tate line
has no horizontal retraction retaining `K_ij`: horizontality would force the
second Kummer form to vanish or make the retraction zero.

Consequently the double-logarithm variation supplies no line-valued section
whose zero is exactly `R=0`, and hence no faithful comparison section for
AJR_N.

## 4. Implication for theta and interpolation

Taking monodromy-invariant norms, Fitting ideals, Plucker minors, or finite
theta products removes the additive branch coordinate.  The surviving
divisors are orbit-wide baseline factors; primitive saturation leaves either
the original simple residual or a Rees power.  Neither gives the required
finite arithmetic Tate-jet certificates.

Therefore a successful AJR_N must contain a genuinely new ingredient: a
number-field polarized realization or arithmetic irregular kernel with a
horizontal section satisfying

`nabla sigma = u R_ij nu`,

where `u` is a nonzero arithmetic unit and the branch cocycle is carried by
an integral lattice.  Constructing such an object is an APR-level theorem;
it cannot be obtained by adding more levels to the standard Kummer or
double-logarithm tower.

## Status

`THEOREM`: the pure Kummer line-quotient obstruction and the failure of a
double-logarithm horizontal retraction under the stated connection model.

`BARRIER`: finite theta/interpolation operations on these connections do not
produce AJR_N.

`TARGET`: a new arithmetic polarized/irregular realization with the strict
horizontal residual equation above.
