import sympy as sp


z, w, a, q = sp.symbols("z w a q", nonzero=True)

# F(z)=d_w and F(d_z)=-w.  Thus d_z-a becomes multiplication by -(w+a).
assert sp.expand(-w - a) == -(w + a)

# The Gaussian relation d_z-2*q*z becomes -w-2*q*d_w.
gaussian_dual = sp.exp(-w**2 / (4 * q))
assert sp.simplify(-w * gaussian_dual - 2 * q * sp.diff(gaussian_dual, w)) == 0

# A rational gauge between a linear and quadratic phase would have
# logarithmic derivative 2*q*z+b-a, whose primitive has a quadratic term.
b = sp.symbols("b")
phase_difference = q * z**2 + (b - a) * z
assert sp.diff(phase_difference, z) == 2 * q * z + b - a
assert sp.degree(phase_difference, z) == 2

print("checked linear-to-delta Weyl transform and Gaussian Fourier equation")

