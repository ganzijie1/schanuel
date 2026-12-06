"""Symbolic audit for Note 1763's rank-one Darboux boundary identity."""

import sympy as s


t, a, b = s.symbols("t a b")
p, q, r, u = s.symbols("p q r u")
P = s.Matrix([[p, q], [r, u]])
delta = s.expand(P.det())
J = s.Matrix([[0, 1], [-1, 0]])
e1 = s.Matrix([1, 0])
e2 = s.Matrix([0, 1])
D = s.diag(t-a, t-a-1)
D1 = s.diag(t+1-a, t-a)

Q = P*D*P.inv()
Q1 = P*D1*P.inv()
rhs = (t-a)**2*J + delta*(P.T.inv()*e2)*(e1.T*P.inv())
assert all(s.factor(v) == 0 for v in Q.T*J*Q1-rhs)
assert Q.subs(t, a)*P[:, 0] == s.zeros(2, 1)
assert Q.subs(t, a+1)*P[:, 1] == s.zeros(2, 1)
assert s.factor(Q.det()-(t-a)*(t-a-1)) == 0

adj = P.adjugate()
Qhat = P*D*adj
Qhat1 = P*D1*adj
rhs_hat = (delta**2*(t-a)**2*J
           + delta*(adj.T*e2)*(e1.T*adj))
assert all(s.factor(v) == 0 for v in Qhat.T*J*Qhat1-rhs_hat)

s00, s01, s10, s11 = s.symbols("s00 s01 s10 s11")
z00, z01, z10, z11 = s.symbols("z00 z01 z10 z11")
S0 = s.Matrix([[s00, s01], [s10, s11]])
S1 = s.Matrix([[z00, z01], [z10, z11]])
B = s.diag(1, b)
lhs_state = S0.T*Qhat.T*J*Qhat1*S1*B
rhs_state = (delta**2*(t-a)**2*S0.T*J*S1*B
             + delta*(S0.T*adj.T*e2)*(e1.T*adj*S1*B))
assert all(s.factor(v) == 0 for v in lhs_state-rhs_state)

print("PASS: every adjacent Darboux step has one rank-one boundary")
