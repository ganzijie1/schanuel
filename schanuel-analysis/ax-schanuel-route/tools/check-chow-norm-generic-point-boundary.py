from math import exp, factorial

import sympy as sp


# A finite norm from a positive-dimensional variety lands in the rational
# function field of the base, not in Qbar.
t, y, c = sp.symbols("t y c")
# In Q(t)[y]/(y^2-t), multiplication by y+c in the basis (1,y).
multiplication = sp.Matrix([[c, t], [1, c]])
finite_norm = sp.expand(multiplication.det())
assert finite_norm == c**2 - t
assert t in finite_norm.free_symbols


# A zero-cycle norm is a resultant/product over algebraic points.
z = sp.symbols("z")
zero_cycle = (z-1)*(z-2)*(z-4)
section = z+3
resultant = sp.resultant(zero_cycle, section, z)
product = sp.prod(section.subs(z, root) for root in [1, 2, 4])
# Sympy's resultant convention has sign (-1)^(deg f deg g).
assert abs(int(resultant)) == int(product) == 140


# Deligne/norm scaling has exact weight equal to cycle degree.
scale = sp.symbols("scale")
scaled_resultant = sp.resultant(zero_cycle, scale*section, z)
assert sp.expand(scaled_resultant - scale**3*resultant) == 0


# An interpolation/Chow specialization uses the chosen algebraic fibre,
# not a separate transcendental generic point.
graph_parameter = sp.symbols("graph_parameter")
graph_equation = graph_parameter - section
graph_elimination = sp.resultant(zero_cycle, graph_equation, z)
expected_graph = sp.prod(graph_parameter-(root+3) for root in [1, 2, 4])
assert sp.expand(graph_elimination - expected_graph) == 0


# Arbitrarily high transverse order leaves the coefficient t unchanged.
x = sp.symbols("x")
jet_cases = []
for order in range(1, 11):
    auxiliary = t*(x-t)**order
    for lower in range(order):
        assert sp.diff(auxiliary, x, lower).subs(x, t) == 0
    first_jet = sp.expand(
        sp.diff(auxiliary, x, order).subs(x, t) / factorial(order))
    assert first_jet == t
    unit_auxiliary = (x-t)**order
    unit_jet = sp.diff(unit_auxiliary, x, order).subs(x, t) / factorial(order)
    assert unit_jet == 1
    jet_cases.append((order, sp.Poly(auxiliary, t, x).total_degree()))


# q_M=exp(-M) is transcendental for nonzero algebraic M by
# Lindemann--Weierstrass; numerically its value tends to zero while J=t
# keeps degree one and coefficient height zero.
small_values = []
for integer in [1, 2, 5, 10, 20, 40]:
    value = exp(-integer)
    assert 0 < value <= exp(-1)
    small_values.append((integer, value))
assert all(small_values[i+1][1] < small_values[i][1]
           for i in range(len(small_values)-1))


# Degree of an algebraic zero-cycle cut by n divisors is Delta*product d_i.
degree_v = 7
divisor_degrees = [2, 3, 5]
cycle_degree = degree_v
for degree in divisor_degrees:
    cycle_degree *= degree
assert cycle_degree == 210


print({"finite_projection_norm": str(finite_norm),
       "zero_cycle_norm": int(product),
       "deligne_scaling_weight": 3,
       "jet_cases": jet_cases,
       "smallest_generic_model_value": small_values[-1],
       "bezout_cycle_degree": cycle_degree})
print("PASS: Chow/norm globalize algebraic fibres, not a generic small value")
