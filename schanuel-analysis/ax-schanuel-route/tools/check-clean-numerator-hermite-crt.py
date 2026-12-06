import importlib.util
from pathlib import Path

import sympy as s

q = s.symbols('q')


def load_pole_checker():
    path = Path(__file__).with_name('check-clean-star-inverse-pole-compression.py')
    spec = importlib.util.spec_from_file_location('pole_checker', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


pc = load_pole_checker()


def coefficient_bits(value):
    value = s.cancel(value)
    return max(abs(int(s.numer(value))).bit_length(),
               int(s.denom(value)).bit_length())


def l1_bits(poly):
    return max(1, int(sum(abs(int(c)) for c in
                          s.Poly(s.expand(poly), q).all_coeffs())).bit_length())


def audit_crt_basis(m):
    S = pc.reduced_q_denominator(m)
    assert s.degree(S, q) == m*m-1
    largest = l1_bits(S)
    count = 0
    for d in range(-(m-1), m):
        h = m-1 if d == 0 else m-abs(d)
        for ell in range(1, h+1):
            quotient = s.cancel(S/(q-d)**ell)
            assert s.denom(quotient) == 1
            largest = max(largest, l1_bits(quotient))
            count += 1
    assert count == m*m-1
    # Elementary l1 bound: every linear root factor costs at most 1+|d|.
    bound = 1+sum((m-1 if d == 0 else m-abs(d))*
                  s.ceiling(s.log(1+abs(d), 2))
                  for d in range(-(m-1), m))
    assert largest <= bound


def partial_fraction_reconstruction(m):
    C = pc.coefficient_matrix(m, s.Integer(3))
    S = pc.reduced_q_denominator(m)
    inverse = C.inv().applyfunc(s.cancel)
    numerator = (inverse*S).applyfunc(s.cancel)
    for i in range(m):
        for j in range(m):
            apart = s.apart(inverse[i, j], q)
            rebuilt = s.cancel(apart*S)
            assert s.expand(rebuilt-numerator[i, j]) == 0
            assert not s.denom(rebuilt).has(q)


def local_inverse_bits(m):
    C = pc.interpolated_matrix(m)
    answer = 0
    for d in range(-(m-1), m):
        h = m-1 if d == 0 else m-abs(d)
        rows = []
        for ell in range(m):
            row = s.zeros(1, m)
            for k in range(ell, m):
                row += (s.factorial(k)/s.factorial(k-ell)
                        *s.Integer(3)**(d*(k-ell))*C[k, :])
            weight = max(h-ell, 0)
            divided = [s.cancel(entry/(q-d)**weight) for entry in row]
            rows.append([entry.subs(q, d) for entry in divided])
        residual_inverse = s.Matrix(rows).inv()
        answer = max(answer, *(coefficient_bits(entry)
                               for entry in residual_inverse))
    return answer


for size in range(2, 10):
    audit_crt_basis(size)

for size in range(1, 4):
    partial_fraction_reconstruction(size)

data = [local_inverse_bits(size) for size in range(2, 5)]
assert data == [4, 14, 34]

print('local inverse bits:', data)
print('PASS: clean numerator Hermite-CRT reduction and local data')
