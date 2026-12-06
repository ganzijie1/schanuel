#!/usr/bin/env python3
"""Check the first-projective-variation identity at even stage two."""
import sympy as sp
from sympy.polys.domains import QQ
from sympy.polys.rings import ring

R,a,b,t=ring('alpha,b,t',QQ);N=5
def z(): return [R.zero]*(N+1)
def c(x): q=z();q[0]=R(x);return q
def mon(k,x): q=z();q[k]=R(x);return q
def add(x,y): return [u+v for u,v in zip(x,y)]
def neg(x): return [-u for u in x]
def mul(x,y):
 q=z()
 for i,u in enumerate(x):
  if u:
   for j,v in enumerate(y[:N+1-i]):
    if v:q[i+j]+=u*v
 return q
def val(x): return next((i for i,u in enumerate(x) if u),N+1)
def shift(x,k): return x[k:]+[R.zero]*k
def ev(x,u): return [v.compose({t:u}) for v in x]
def mm(A,B): return [[add(mul(A[i][0],B[0][j]),mul(A[i][1],B[1][j]))
                      for j in range(2)] for i in range(2)]
def mv(A,x): return [add(mul(A[i][0],x[0]),mul(A[i][1],x[1]))
                     for i in range(2)]
def adj(P): return [[P[1][1],neg(P[0][1])],
                    [neg(P[1][0]),P[0][0]]]
def left_diag(P,x,y):
 return [[mul(P[0][0],x),mul(P[0][1],y)],
         [mul(P[1][0],x),mul(P[1][1],y)]]


def advance(S,r):
 S0=[[ev(f,r*a) for f in row] for row in S]
 S1=[[ev(f,r*a+1) for f in row] for row in S]
 x=mv(S0,[c(1),mon(r,1)]);y=mv(S1,[c(1),mon(r,b)])
 P=[[x[0],y[0]],[x[1],y[1]]]
 Q=mm(left_diag(P,c(t-r*a),c(t-r*a-1)),adj(P))
 qv=min(val(f) for row in Q for f in row)
 return mm([[shift(f,qv) for f in row] for row in Q],S)


def check_stage_two():
 S=[[c((b-1)*t+1),c(-1)],[c(b),c((b-1)*t-b)]]
 S=advance(advance(S,1),2)
 v00,v10=val(S[0][0]),val(S[1][0])
 f0=S[0][0][v00].as_expr();f1=S[0][0][v00+1].as_expr()
 g0=S[1][0][v10].as_expr();g1=S[1][0][v10+1].as_expr()
 ae,be,te=a.as_expr(),b.as_expr(),t.as_expr();q=3*ae
 R1=sp.cancel((f1*g0-f0*g1)/g0**2)
 rem=sp.cancel(R1-R1.subs(te,q)
               -(te-q)*(R1.subs(te,q+1)-R1.subs(te,q)))
 tangent=sp.cancel(rem/((te-q)*(te-q-1)))

 J1=(be-1)*(ae+1)**2+4*ae
 T1=ae+1;M1=ae-1;p2=2*ae+1;m2=2*ae-1
 J2=be*(T1*p2)**2-(M1*m2)**2
 u2=be*T1**2*p2-M1**2*m2
 L2=sp.expand(u2*(te-4*ae)+((2*ae-1)*u2+J2)/2)
 expected=2*ae*J1**2*L2/(be**2*(ae-1)**3*(ae+1)**3
                           *(te-2*ae)*(te-2*ae-1))
 assert sp.cancel(tangent-expected)==0


if __name__=='__main__':
 check_stage_two()
 print('PASS: the stage-two exceptional output is the R_1 interpolation remainder')
 print('PASS: after the old nodal factor cancels, the residual is exactly L_2')
