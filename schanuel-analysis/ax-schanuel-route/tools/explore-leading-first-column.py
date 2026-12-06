#!/usr/bin/env python3
"""Inspect the leading first-column functions at a generic rational chamber point."""
import sympy as s

t=s.symbols('t'); a=s.Rational(3,2); b=s.Integer(3); N=25
def z():return [s.S.Zero]*(N+1)
def c(x):q=z();q[0]=x;return q
def m(k,x):q=z();q[k]=x;return q
def add(x,y):return [s.expand(u+v) for u,v in zip(x,y)]
def neg(x):return [-u for u in x]
def mul(x,y):
 q=z()
 for i,u in enumerate(x):
  if u:
   for j,v in enumerate(y[:N+1-i]):
    if v:q[i+j]+=u*v
 return [s.expand(u) for u in q]
def sc(x,k):return [s.expand(k*u) for u in x]
def val(x):return next((i for i,u in enumerate(x) if u!=0),N+1)
def sh(x,k):return x[k:]+[s.S.Zero]*k
def ev(x,u):return [s.expand(s.sympify(v).subs(t,u)) for v in x]
def mm(A,B):return [[add(mul(A[i][0],B[0][j]),mul(A[i][1],B[1][j])) for j in range(2)] for i in range(2)]
def mv(A,x):return [add(mul(A[i][0],x[0]),mul(A[i][1],x[1])) for i in range(2)]
def det(x,y):return add(mul(x[0],y[1]),neg(mul(x[1],y[0])))
def adj(P):return [[P[1][1],neg(P[0][1])],[neg(P[1][0]),P[0][0]]]
def ld(P,x,y):return [[mul(P[0][0],x),mul(P[0][1],y)],[mul(P[1][0],x),mul(P[1][1],y)]]

S=[[c((b-1)*t+1),c(-1)],[c(b),c((b-1)*t-b)]]
for r in range(1,7):
 vals=[[val(f) for f in row] for row in S]
 print('stage',r-1,'vals',vals)
 print(' lead col',s.factor(S[0][0][vals[0][0]]),s.factor(S[1][0][vals[1][0]]))
 S0=[[ev(f,r*a) for f in row] for row in S]
 S1=[[ev(f,r*a+1) for f in row] for row in S]
 x=mv(S0,[c(1),m(r,1)]);y=mv(S1,[c(1),m(r,b)])
 d=det(x,y); print(' delta',val(d),s.factor(d[val(d)]))
 P=[[x[0],y[0]],[x[1],y[1]]];A=adj(P)
 Q=mm(ld(P,c(t-r*a),c(t-r*a-1)),A)
 qv=min(val(f) for row in Q for f in row);print(' qv',qv)
 Q=[[sh(f,qv) for f in row] for row in Q]
 S=mm(Q,S)
