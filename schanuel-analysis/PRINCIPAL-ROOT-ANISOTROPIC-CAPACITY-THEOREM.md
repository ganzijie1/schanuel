# Principal-root anisotropic capacity theorem

## 1. Setup

Let

```text
U=V^2+sV-c,
Z_x=m_x U+t_x V,
P(Z)=sum_(h=0)^(n-1) p_h Z^h.
```

At every node `x`, allow all ordinary jets `partial_Z^d`, `0<=d<n`, and
the two quotient columns obtained by multiplying by `V^epsilon`,
`epsilon=0,1`.  Form any `2n x 2n` chart in `Q[V]_(<2n)`.

## 2. Exact confluent formula

Let

```text
R_n=product_(h=0)^(n-1) p_h^2.
```

Its chart coefficient is zero if any selected column has positive jet order.
If every selected column has jet order zero, construct a `2n x 2n` matrix
`C` whose rows are indexed by `(h,parity)`, `0<=h<n`, and whose column for
the node `(m,t)` is

```text
epsilon=0:  C[(h,0)]=m^h,
            C[(h,1)]=0;

epsilon=1:  C[(h,0)]=h m^(h-1)(ms+t),
            C[(h,1)]=m^h.                            (1)
```

The first entry in `(1)` is interpreted as zero at `h=0`.  Then, with rows
ordered by the powers `V^0,V^1,...,V^(2n-1)`,

```text
[R_n] det(chart)=det C.                              (2)
```

This is a confluent Vandermonde formula.  The horizontal parameters `t`
can change individual charts, but they do not increase the rank of the odd
row projection at a fixed `m`.

## 3. Proof

Expand the root coefficient by assigning two selected columns to every
level `h`.  A column assigned to level `h` is a scalar multiple of

```text
V^epsilon (mU+tV)^(h-d)
```

and has degree at most `2(h-d)+epsilon` in `V`.

For each `k`, the `2(k+1)` columns assigned to levels `0,...,k` lie in the
`2k+2` dimensional flag `Q[V]_(<=2k+1)`.  If their determinant term is
nonzero, they form a basis of that flag.  Modulo
`Q[V]_(<=2k-1)`, every positive jet vanishes.  Induction on `k` therefore
shows that a nonzero root term can use only zero jets.

For a zero jet, the coefficients of `V^(2h)` and `V^(2h+1)` are exactly
those displayed in `(1)`: the coefficient of `V^(2h-1)` in `Z^h` is
`h m^(h-1)(ms+t)`.  Expanding `det C` assigns every row `(h,parity)` once,
which is precisely the expansion selecting every `p_h` twice.  Lower flag
terms cannot alter the determinant.  This proves `(2)`.

## 4. Capacity corollary

Project `C` to the `n` odd rows `(h,1)`.  Epsilon-zero columns map to zero;
every epsilon-one column over a fixed `m` maps to the same vector

```text
v(m)=(1,m,...,m^(n-1)).                              (3)
```

If the node pool contains only `M` distinct `m` values, this projection has
rank at most `M`.  An invertible `C` must project onto all `n` odd rows, so

```text
[R_n] det(chart) != 0  implies  M>=n.                (4)
```

Conversely, with `n` distinct `m` values, select the zero-jet epsilon pair
at each value.  Matrix `C` becomes block triangular and

```text
det C=plus_or_minus Vandermonde(m_1,...,m_n)^2 != 0. (5)
```

Thus the principal root occurs in the complete chart family if and only if
the pool has at least `n` distinct values in the pole-leading `m` direction.
No number of `t` layers and no positive jets can compensate for a shortage
of distinct `m` values.

## 5. Roy-scale consequence

In the binary additive model, `n=A+1=N^(t0+o(1))`, while Roy's node axis has
only `L=N^(s1+o(1))` distinct `m` values and admissibility has `s1<t0`.
For all sufficiently large `N`, `L<n`, so the actual node box misses `R_n`.

This is an exact obstruction to compressing the universal affine-slot proof
inside the fixed binary quadratic model.  It does not obstruct the full Roy
coefficient box, where the origin multiplicity constraints, growing spectral
degree, and possible exterior use of several auxiliary vectors change the
target module.  Those structures must now be included.

Complete modular audits verify `(2)` on all 1,820 charts for `n=2` with four
nodes and all 134,596 charts for `n=3` with four nodes.  See
`computations/root_capacity_formula_audit.py`.  The earlier symbolic and
random-projection checks remain in
`computations/root_capacity_symbolic_a1.py` and
`computations/root_capacity_random_projection.py`.
