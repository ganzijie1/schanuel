#!/usr/bin/env python3
"""Generic rational specialization for deeper grouped-carry valuations."""
from fractions import Fraction as F

N=45; a=F(3,2); b=F(3)
def z(): return [F(0)]*(N+1)
def c(x): q=z(); q[0]=x; return q
def m(k,x): q=z(); q[k]=x; return q
def add(x,y): return [u+v for u,v in zip(x,y)]
def neg(x): return [-u for u in x]
def mul(x,y):
 q=z()
 for i,u in enumerate(x):
  if u:
   for j,v in enumerate(y[:N+1-i]):
    if v:q[i+j]+=u*v
 return q
def sc(x,k):return [k*u for u in x]
def val(x):return next((i for i,u in enumerate(x) if u),N+1)
def sh(x,k):return x[k:]+[F(0)]*k
def mm(A,B):return [[add(mul(A[i][0],B[0][j]),mul(A[i][1],B[1][j])) for j in range(2)] for i in range(2)]
def mv(A,x):return [add(mul(A[i][0],x[0]),mul(A[i][1],x[1])) for i in range(2)]
def det(x,y):return add(mul(x[0],y[1]),neg(mul(x[1],y[0])))
def adj(P):return [[P[1][1],neg(P[0][1])],[neg(P[1][0]),P[0][0]]]
def ld(P,x):return [[sc(P[0][0],x),sc(P[0][1],x-1)],[sc(P[1][0],x),sc(P[1][1],x-1)]]
def initial(x):return [[c((b-1)*x+1),c(-1)],[c(b),c((b-1)*x-b)]]

depth=9
V={(r,e):initial(r*a+e) for r in range(1,depth+1) for e in (0,1)}
for r in range(1,depth+1):
 x=mv(V[r,0],[c(1),m(r,1)]); y=mv(V[r,1],[c(1),m(r,b)])
 d=det(x,y)
 print(r,"delta",val(d),"lead sign",1 if d[val(d)]>0 else -1)
 if r==depth:break
 P=[[x[0],y[0]],[x[1],y[1]]]; A=adj(P)
 probe=mm(ld(P,F(1)),A); qv=min(val(f) for row in probe for f in row)
 for future in range(r+1,depth+1):
  for e in (0,1):
   Q=mm(ld(P,(future-r)*a+e),A)
   Q=[[sh(f,qv) for f in row] for row in Q]
   V[future,e]=mm(Q,V[future,e])
 print("  q",qv,"S",[[val(f) for f in row] for row in V[r+1,0]])
