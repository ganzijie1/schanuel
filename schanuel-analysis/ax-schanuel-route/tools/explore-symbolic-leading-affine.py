#!/usr/bin/env python3
"""Symbolic first residual affine pairs for the principal grouped carry."""
import sympy as sp
from sympy.polys.domains import QQ
from sympy.polys.rings import ring
R,a,b,t=ring('alpha,b,t',QQ);N=7
def z():return [R.zero]*(N+1)
def c(x):q=z();q[0]=R(x);return q
def m(k,x):q=z();q[k]=R(x);return q
def add(x,y):return [u+v for u,v in zip(x,y)]
def neg(x):return [-u for u in x]
def mul(x,y):
 q=z()
 for i,u in enumerate(x):
  if u:
   for j,v in enumerate(y[:N+1-i]):
    if v:q[i+j]+=u*v
 return q
def sc(x,k):return [k*u for u in x]
def val(x):return next((i for i,u in enumerate(x) if u),N+1)
def sh(x,k):return x[k:]+[R.zero]*k
def ev(x,u):return [v.compose({t:u}) for v in x]
def mm(A,B):return [[add(mul(A[i][0],B[0][j]),mul(A[i][1],B[1][j])) for j in range(2)] for i in range(2)]
def mv(A,x):return [add(mul(A[i][0],x[0]),mul(A[i][1],x[1])) for i in range(2)]
def det(x,y):return add(mul(x[0],y[1]),neg(mul(x[1],y[0])))
def adj(P):return [[P[1][1],neg(P[0][1])],[neg(P[1][0]),P[0][0]]]
def ld(P,x,y):return [[mul(P[0][0],x),mul(P[0][1],y)],[mul(P[1][0],x),mul(P[1][1],y)]]
S=[[c((b-1)*t+1),c(-1)],[c(b),c((b-1)*t-b)]]
for r in range(1,4):
 vals=[[val(f) for f in row] for row in S]
 print('stage',r-1,'vals',vals)
 print(' F=',sp.factor(S[0][0][vals[0][0]].as_expr()))
 print(' G=',sp.factor(S[1][0][vals[1][0]].as_expr()))
 print(' H=',sp.factor(S[0][1][vals[0][1]].as_expr()))
 print(' L=',sp.factor(S[1][1][vals[1][1]].as_expr()))
 if r-1==2:
  print(' F_next=',sp.factor(S[0][0][vals[0][0]+1].as_expr()))
  print(' G_next=',sp.factor(S[1][0][vals[1][0]+1].as_expr()))
  f0=S[0][0][vals[0][0]].as_expr();g0=S[1][0][vals[1][0]].as_expr()
  f1=S[0][0][vals[0][0]+1].as_expr();g1=S[1][0][vals[1][0]+1].as_expr()
  ae=a.as_expr();te=t.as_expr();qnext=3*ae
  R1=sp.cancel((f1*g0-f0*g1)/g0**2)
  rem=sp.cancel(R1-R1.subs(te,qnext)
                -(te-qnext)*(R1.subs(te,qnext+1)-R1.subs(te,qnext)))
  tangent=sp.factor(sp.cancel(rem/((te-qnext)*(te-qnext-1))))
  print(' tangent_remainder=',tangent)
 S0=[[ev(f,r*a) for f in row] for row in S];S1=[[ev(f,r*a+1) for f in row] for row in S]
 x=mv(S0,[c(1),m(r,1)]);y=mv(S1,[c(1),m(r,b)])
 P=[[x[0],y[0]],[x[1],y[1]]];A=adj(P)
 Q=mm(ld(P,c(t-r*a),c(t-r*a-1)),A)
 qv=min(val(f) for row in Q for f in row)
 Q=[[sh(f,qv) for f in row] for row in Q];S=mm(Q,S)

# The loop leaves the first genuinely new odd state (stage three).  Print
# both columns so the exceptional even-to-odd half-step can be studied.
vals=[[val(f) for f in row] for row in S]
print('stage 3 vals',vals)
print(' F=',sp.factor(S[0][0][vals[0][0]].as_expr()))
print(' G=',sp.factor(S[1][0][vals[1][0]].as_expr()))
print(' H=',sp.factor(S[0][1][vals[0][1]].as_expr()))
print(' L=',sp.factor(S[1][1][vals[1][1]].as_expr()))
